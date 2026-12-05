"""V2-022 (check_access_permissions) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): Input [organiser, exclude_team] → teams có member (member_count>0), team can_change_teams, team can_create_events, team can_change_organiser_settings, organiser.events / quyền theo event
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): exclude_team
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators.organiser import check_access_permissions
from tests.factories import EventFactory, TeamFactory, UserFactory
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

FULL = dict(all_events=True, can_change_teams=True, can_create_events=True,
            can_change_organiser_settings=True, can_change_event_settings=True)

MSG_TEAMS = "There must be at least one team with the permission to change teams"

def _team(organiser, members=1, limit_events=(), **flags):
    team = TeamFactory(organiser=organiser, **{**FULL, **flags})
    for _ in range(members):
        team.members.add(UserFactory())
    team.limit_events.set(limit_events)
    return team

pytestmark = pytest.mark.django_db

def test_U024_BB_01(organiser):
    _team(organiser)
    EventFactory(organiser=organiser)
    assert check_access_permissions(organiser, exclude_team=None) == []

def test_U024_BB_02(organiser):
    _team(organiser, can_create_events=False, can_change_organiser_settings=False)
    t2 = _team(organiser)
    result = check_access_permissions(organiser, exclude_team=t2)
    assert [(code, str(msg)) for code, msg in result] == [
        ("no_can_create_events", "Nobody on your teams has the permission to create new events."),
        ("no_can_change_organiser_settings",
         "Nobody on your teams has the permission to change organiser-level settings."),
    ]

def test_U024_BB_03(organiser):
    _team(organiser, can_change_event_settings=False)
    _team(organiser, members=0)
    EventFactory(organiser=organiser, name="Conf")
    result = check_access_permissions(organiser, exclude_team=None)
    assert [(code, str(msg)) for code, msg in result] == [
        ("no_can_change_event_settings",
         "Nobody on your teams has the permissions to change settings for the event Conf"),
    ]

def test_U024_BB_05(organiser):
    _team(organiser, all_events=False)
    EventFactory(organiser=organiser, name="Conf")
    with pytest.raises(ValidationError) as exc:
        check_access_permissions(organiser)
    assert exc.value.messages == [
        "There must be at least one team with access to every event. "
        "Currently, nobody has access to Conf."
    ]

@pytest.mark.parametrize('members, flags', [(1, {'can_change_teams': False})], ids=['U024-BB-04'])
def test_no_team_can_change_teams(organiser, members, flags):
    _team(organiser, members=members, **flags)
    EventFactory(organiser=organiser)
    with pytest.raises(ValidationError, match=MSG_TEAMS):
        check_access_permissions(organiser)

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_U024_BB_06(organiser):
    _team(organiser)
    assert check_access_permissions(organiser) == []

@pytest.mark.parametrize('members, flags', [(1, {'can_change_teams': False}), (0, {})], ids=['U024-BB-07', 'U024-BB-08'])
def test_no_team_can_change_teams_bva(organiser, members, flags):
    _team(organiser, members=members, **flags)
    EventFactory(organiser=organiser)
    with pytest.raises(ValidationError, match=MSG_TEAMS):
        check_access_permissions(organiser)

def test_U024_BB_09(organiser):
    e1 = EventFactory(organiser=organiser, name="E1")
    EventFactory(organiser=organiser, name="E2")
    _team(organiser, all_events=False, limit_events=[e1])
    with pytest.raises(ValidationError) as exc:
        check_access_permissions(organiser)
    assert "E2" in exc.value.messages[0]
