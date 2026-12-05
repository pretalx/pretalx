"""V2-022 (check_access_permissions) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: Input [organiser, exclude_team] → teams có member (member_count>0), team can_change_teams, team can_create_events, team can_change_organiser_settings, organiser.events / quyền theo event (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U024 (check_access_permissions) — Bộ test Biên & Cận biên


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


def test_U024_BB_06(organiser):
    _team(organiser)
    assert check_access_permissions(organiser) == []


@pytest.mark.parametrize('members, flags', [(1, {'can_change_teams': False}), (0, {})], ids=['U024-BB-07', 'U024-BB-08'])
def test_no_team_can_change_teams(organiser, members, flags):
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
