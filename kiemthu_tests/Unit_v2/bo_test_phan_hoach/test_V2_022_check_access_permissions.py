"""V2-022 (check_access_permissions) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: Input [organiser, exclude_team] → teams có member (member_count>0), team can_change_teams, team can_create_events, team can_change_organiser_settings, organiser.events / quyền theo event, exclude_team (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U024 (check_access_permissions) — Bộ test Phân hoạch
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators.organiser import check_access_permissions
from tests.factories import EventFactory, TeamFactory, UserFactory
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
