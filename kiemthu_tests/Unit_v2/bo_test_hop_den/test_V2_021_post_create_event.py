"""V2-021 (post_create_event) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): display_settings
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): deadline, event.logo, user.teams (quyền điều khiển)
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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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


def test_U140_BB_07(event, user, mocker):
    _control_team(user, event.organiser)
    event.display_settings = {"header_pattern": ""}
    save, _ = _spy_event(mocker, event)
    domain.post_create_event(
        event,
        user=user,
        display_settings={"header_pattern": "topo", "imprint_url": "https://example.org"},
    )
    assert event.display_settings["header_pattern"] == "topo"
    assert event.display_settings["imprint_url"] == "https://example.org"
    save.assert_called_once_with(update_fields=["display_settings"])
