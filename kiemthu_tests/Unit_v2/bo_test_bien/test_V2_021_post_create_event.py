"""V2-021 (post_create_event) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: display_settings (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U140 (post_create_event) — Bộ test Biên & Cận biên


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
