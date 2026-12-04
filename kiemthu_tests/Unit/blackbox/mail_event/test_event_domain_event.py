import datetime as dt

import pytest

from pretalx.event.domain import event as domain
from pretalx.event.models import Event
from pretalx.schedule.models import Availability
from pretalx.submission.models import CfP
from tests.factories import (
    AvailabilityFactory,
    EventExtraLinkFactory,
    EventFactory,
    MailTemplateFactory,
    ReviewPhaseFactory,
    RoomFactory,
    SubmissionFactory,
    SubmissionTypeFactory,
    TagFactory,
    TalkSlotFactory,
    TeamFactory,
    TrackFactory,
)

pytestmark = pytest.mark.django_db
D = dt.date


def T(day, hour=10):
    return dt.datetime(2026, 6, day, hour, 0, tzinfo=dt.UTC)


def P(month, day):
    return dt.datetime(2026, month, day, 0, 0, tzinfo=dt.UTC)


# ---------- post_create_event (U140) ----------


def _control_team(user, organiser, **flags):
    defaults = dict(all_events=True, can_change_event_settings=True, can_change_submissions=True)
    team = TeamFactory(organiser=organiser, **{**defaults, **flags})
    team.members.add(user)
    return team


def _spy_event(mocker, event):
    save = mocker.patch.object(event, "save")
    img = mocker.patch.object(event, "process_image")
    return save, img


def test_U140_BB_01(event, user, mocker):
    _control_team(user, event.organiser)
    deadline = event.cfp.deadline
    teams = event.organiser.teams.count()
    save, img = _spy_event(mocker, event)
    domain.post_create_event(event, user=user, deadline=None, display_settings=None)
    event.cfp.refresh_from_db()
    assert event.cfp.deadline == deadline
    save.assert_not_called()
    img.assert_not_called()
    assert event.organiser.teams.count() == teams


def test_U140_BB_02(event, user, mocker):
    event.timezone = "Europe/Berlin"
    event.logo = "logo.png"
    event.display_settings = {"header_pattern": ""}
    _control_team(user, event.organiser, can_change_submissions=False)
    save, img = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, deadline=dt.datetime(2027, 1, 1, 12, 0),
        display_settings={"header_pattern": "topo", "imprint_url": ""},
    )
    event.cfp.refresh_from_db()
    assert event.cfp.deadline == dt.datetime(2027, 1, 1, 12, 0, tzinfo=event.tz)
    assert event.display_settings == {"header_pattern": "topo"}
    save.assert_called_once_with(update_fields=["display_settings"])
    img.assert_called_once_with("logo")
    team = event.organiser.teams.get(name=f"Team {event.name}")
    assert team.can_change_event_settings and team.can_change_submissions
    assert user in team.members.all()
    assert event in team.limit_events.all()


def test_U140_BB_03(event, user, mocker):
    _control_team(user, TeamFactory().organiser)
    before = dict(event.display_settings)
    teams = event.organiser.teams.count()
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "", "imprint_url": None}
    )
    assert event.display_settings == before
    save.assert_not_called()
    assert event.organiser.teams.count() == teams + 1
    assert event.organiser.teams.filter(members=user).exists()


def test_U140_BB_04(event, user):
    event.timezone = "Europe/Berlin"
    _control_team(user, event.organiser)
    deadline = event.cfp.deadline
    with pytest.raises(TypeError):
        domain.post_create_event(event, user=user, deadline="2027-01-01")
    event.cfp.refresh_from_db()
    assert event.cfp.deadline == deadline


def test_U140_BB_05(event, user, mocker):
    _control_team(user, event.organiser)
    before = dict(event.display_settings)
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "", "imprint_url": None}
    )
    assert event.display_settings == before
    save.assert_not_called()


def test_U140_BB_06(event, user, mocker):
    _control_team(user, event.organiser)
    event.display_settings = {"header_pattern": ""}
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event, user=user, display_settings={"header_pattern": "topo", "imprint_url": None}
    )
    assert event.display_settings["header_pattern"] == "topo"
    save.assert_called_once_with(update_fields=["display_settings"])


# ---------- copy_event_data (U002) ----------


def _pair(src_from=D(2026, 6, 10), offset=0):
    source = EventFactory(date_from=src_from, date_to=src_from + dt.timedelta(days=2))
    start = src_from + dt.timedelta(days=offset)
    target = EventFactory(date_from=start, date_to=start + dt.timedelta(days=2))
    return source, target


def _only_phase(event, start, end, active=True):
    event.review_phases.all().delete()
    return ReviewPhaseFactory(event=event, start=start, end=end, is_active=active)


def test_U002_BB_01(mocker):
    source, event = _pair()
    source.locale, source.locales, source.primary_color = "de", ["de", "en"], "#123456"
    source.save()
    EventExtraLinkFactory(event=source)
    TrackFactory(event=source)
    TagFactory(event=source)
    room = RoomFactory(event=source)
    AvailabilityFactory(event=source, room=room, start=T(10, 9), end=T(10, 17))
    source.settings.set("foo", "bar")
    _only_phase(source, P(5, 1), P(5, 10))
    SubmissionTypeFactory(event=source, name="Workshop")
    MailTemplateFactory(event=source, subject="Custom")
    old_default = event.cfp.default_type_id
    init = mocker.patch.object(domain, "initialise_event", wraps=domain.initialise_event)
    signal = mocker.patch.object(domain.event_copy_data, "send")
    domain.copy_event_data(event, source)
    assert (event.locale, event.primary_color) == ("de", "#123456")
    assert event.extra_links.count() == event.tracks.count() == event.tags.count() == 1
    new_room = event.rooms.get()
    av = new_room.availabilities.get()
    assert (av.start, av.end) == (T(10, 9), T(10, 17))
    assert event.settings.get("foo") == "bar"
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 1), P(5, 10), False)
    cfp = CfP.objects.select_related("default_type").get(event=event)
    assert cfp.default_type.name == source.cfp.default_type.name
    assert cfp.default_type_id != old_default
    assert not event.submission_types.filter(pk=old_default).exists()
    assert event.mail_templates.filter(subject="Custom").exists()
    init.assert_called_once_with(event)
    assert signal.call_args.kwargs["other"] == source.slug


def test_U002_BB_02(mocker):
    source, event = _pair(offset=30)
    source.primary_color = "#123456"
    source.save()
    event.primary_color = "#abcdef"
    event.save()
    track = TrackFactory(event=source)
    team = TeamFactory(organiser=event.organiser)
    team.limit_tracks.add(track)
    RoomFactory(event=source, hidden=True)
    source.settings.set("logo_file", "file://abc.png")
    _only_phase(source, None, None)
    source.mail_templates.all().delete()
    MailTemplateFactory(event=source, subject="AUTO", is_auto_created=True)
    spy = mocker.spy(CfP, "copy_data_from")
    domain.copy_event_data(event, source, skip_attributes=["primary_color"], teams=[team])
    event.refresh_from_db()
    assert event.primary_color == "#abcdef"
    assert spy.call_args.kwargs["skip_attributes"] == ["primary_color"]
    assert event in team.limit_events.all()
    assert team.limit_tracks.filter(event=event).count() == 1
    assert not event.rooms.exists()
    assert not event.settings._objects.filter(key="logo_file").exists()
    phase = event.review_phases.get()
    assert (phase.start, phase.end) == (None, None)
    assert not event.mail_templates.filter(subject="AUTO").exists()


def test_U002_BB_03():
    source, event = _pair(offset=-1)
    RoomFactory(event=event)
    RoomFactory(event=source)
    RoomFactory(event=source)
    other_track = TrackFactory()
    team = TeamFactory(organiser=event.organiser)
    team.limit_tracks.add(other_track)
    _only_phase(source, P(5, 10), P(5, 20))
    domain.copy_event_data(event, source, skip_attributes=["khong_ton_tai"], teams=[team])
    assert event in team.limit_events.all()
    assert list(team.limit_tracks.all()) == [other_track]
    assert event.rooms.count() == 1
    assert not Availability.objects.filter(event=event).exists()
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 9), P(5, 19), False)


def test_U002_BB_04():
    source, event = _pair()
    old_pks = set(event.review_phases.values_list("pk", flat=True))
    _only_phase(source, P(5, 1), P(5, 10))
    domain.copy_event_data(event, source)
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 1), P(5, 10), False)
    assert phase.pk not in old_pks


def test_U002_BB_05():
    source, event = _pair(offset=-1)
    room = RoomFactory(event=source)
    AvailabilityFactory(event=source, room=room, start=T(10, 9), end=T(10, 17))
    domain.copy_event_data(event, source, teams=())
    av = event.rooms.get().availabilities.get()
    assert (av.start, av.end) == (T(9, 9), T(9, 17))


def test_U002_BB_06():
    source, event = _pair(offset=1)
    _only_phase(source, P(5, 1), None)
    domain.copy_event_data(event, source)
    phase = event.review_phases.get()
    assert (phase.start, phase.end, phase.is_active) == (P(5, 2), None, False)


# ---------- apply_date_edit (U211) ----------


@pytest.fixture
def dated_event():
    return EventFactory(date_from=D(2026, 6, 10), date_to=D(2026, 6, 12))


def _slot(event, start):
    sub = SubmissionFactory(event=event)
    if start is None:
        return TalkSlotFactory(submission=sub, start=None, end=None, room=None)
    return TalkSlotFactory(submission=sub, start=start, end=start + dt.timedelta(hours=1))


def _edit(event, new_from, new_to, mocker):
    old = Event.objects.get(pk=event.pk)
    event.date_from, event.date_to = new_from, new_to
    move = mocker.patch.object(domain, "_move_slots", wraps=domain._move_slots)
    domain.apply_date_edit(event, old)
    return move


def _avail(event):
    return AvailabilityFactory(event=event, start=T(10, 9), end=T(10, 17))


def test_U211_BB_01(dated_event, mocker):
    slot = _slot(dated_event, T(10))
    move = _edit(dated_event, D(2026, 6, 11), D(2026, 6, 13), mocker)
    move.assert_called_once_with(dated_event, dt.timedelta(days=1))
    slot.refresh_from_db()
    assert slot.start == T(11) and slot.room_id is not None


def test_U211_BB_02(dated_event, mocker):
    a, b = _slot(dated_event, T(10)), _slot(dated_event, T(12))
    move = _edit(dated_event, D(2026, 6, 12), D(2026, 6, 13), mocker)
    move.assert_called_once_with(dated_event, dt.timedelta(days=2))
    a.refresh_from_db()
    b.refresh_from_db()
    assert a.start == T(12)
    assert (b.start, b.end, b.room_id) == (None, None, None)


@pytest.mark.parametrize(
    "slot_day, new_from, new_to",
    [(11, D(2026, 6, 10), D(2026, 6, 14)), (12, D(2026, 6, 10), D(2026, 6, 13))],
    ids=["U211-BB-03", "U211-BB-09"],
)
def test_apply_date_edit_longer(dated_event, mocker, slot_day, new_from, new_to):
    slot = _slot(dated_event, T(slot_day))
    av = _avail(dated_event)
    move = _edit(dated_event, new_from, new_to, mocker)
    move.assert_not_called()
    slot.refresh_from_db()
    av.refresh_from_db()
    assert slot.start == T(slot_day)
    assert (av.start, av.end) == (T(10, 9), T(10, 17))


@pytest.mark.parametrize("dummy", [4, 5], ids=["U211-BB-04", "U211-BB-05"])
def test_apply_date_edit_no_scheduled(dated_event, mocker, dummy):
    slot = _slot(dated_event, None)
    av = _avail(dated_event)
    move = _edit(dated_event, D(2026, 6, 11), D(2026, 6, 12), mocker)
    move.assert_not_called()
    slot.refresh_from_db()
    assert slot.start is None
    assert Availability.objects.get(pk=av.pk).start == T(10, 9)


@pytest.mark.parametrize(
    "new_from",
    [D(2026, 6, 10), D(2026, 6, 9)],
    ids=["U211-BB-06", "U211-BB-10"],
)
def test_apply_date_edit_unchanged(dated_event, mocker, new_from):
    slot = _slot(dated_event, T(10))
    av = _avail(dated_event)
    _edit(dated_event, new_from, D(2026, 6, 12), mocker)
    slot.refresh_from_db()
    av.refresh_from_db()
    assert slot.start == T(10) and slot.room_id is not None
    assert (av.start, av.end) == (T(10, 9), T(10, 17))


def test_U211_BB_07(dated_event, mocker):
    a, b = _slot(dated_event, T(10)), _slot(dated_event, T(11))
    av = _avail(dated_event)
    move = _edit(dated_event, D(2026, 6, 11), D(2026, 6, 12), mocker)
    move.assert_not_called()
    a.refresh_from_db()
    b.refresh_from_db()
    assert (a.start, a.end, a.room_id) == (None, None, None)
    assert b.start == T(11)
    assert not Availability.objects.filter(pk=av.pk).exists()


def test_U211_BB_08(dated_event, mocker):
    slots = [_slot(dated_event, T(d)) for d in (10, 11, 12)]
    _edit(dated_event, D(2026, 6, 10), D(2026, 6, 11), mocker)
    for s in slots:
        s.refresh_from_db()
    assert [s.start for s in slots] == [T(10), T(11), None]
    assert (slots[2].end, slots[2].room_id) == (None, None)
