# U211 (apply_date_edit) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('slot_day, new_from, new_to', [(11, D(2026, 6, 10), D(2026, 6, 14))], ids=['U211-BB-03'])
def test_apply_date_edit_longer(dated_event, mocker, slot_day, new_from, new_to):
    slot = _slot(dated_event, T(slot_day))
    av = _avail(dated_event)
    move = _edit(dated_event, new_from, new_to, mocker)
    move.assert_not_called()
    slot.refresh_from_db()
    av.refresh_from_db()
    assert slot.start == T(slot_day)
    assert (av.start, av.end) == (T(10, 9), T(10, 17))


@pytest.mark.parametrize('dummy', [4], ids=['U211-BB-04'])
def test_apply_date_edit_no_scheduled(dated_event, mocker, dummy):
    slot = _slot(dated_event, None)
    av = _avail(dated_event)
    move = _edit(dated_event, D(2026, 6, 11), D(2026, 6, 12), mocker)
    move.assert_not_called()
    slot.refresh_from_db()
    assert slot.start is None
    assert Availability.objects.get(pk=av.pk).start == T(10, 9)
