"""V2-001 (copy_event_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.date_from & source.date_from (chênh lệch ngày), teams, review_phase.start/end
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): skip_attributes, event.rooms, source.rooms, source.settings (hierarkey), source.cfp.default_type, source.mail_templates.is_auto_created
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
from tests.factories import EventFactory, OrganiserFactory, UserFactory

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

@pytest.fixture
def organiser(db):
    return OrganiserFactory()

@pytest.fixture
def event(organiser):
    return EventFactory(organiser=organiser, name="Conf")

@pytest.fixture
def user(db):
    return UserFactory()

pytestmark = pytest.mark.django_db

D = dt.date

def T(day, hour=10):
    return dt.datetime(2026, 6, day, hour, 0, tzinfo=dt.UTC)

def P(month, day):
    return dt.datetime(2026, month, day, 0, 0, tzinfo=dt.UTC)

def _control_team(user, organiser, **flags):
    defaults = dict(all_events=True, can_change_event_settings=True, can_change_submissions=True)
    team = TeamFactory(organiser=organiser, **{**defaults, **flags})
    team.members.add(user)
    return team

def _spy_event(mocker, event):
    save = mocker.patch.object(event, "save")
    img = mocker.patch.object(event, "process_image")
    return save, img

def _pair(src_from=D(2026, 6, 10), offset=0):
    source = EventFactory(date_from=src_from, date_to=src_from + dt.timedelta(days=2))
    start = src_from + dt.timedelta(days=offset)
    target = EventFactory(date_from=start, date_to=start + dt.timedelta(days=2))
    return source, target

def _only_phase(event, start, end, active=True):
    event.review_phases.all().delete()
    return ReviewPhaseFactory(event=event, start=start, end=end, is_active=active)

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
