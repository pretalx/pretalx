import pytest
from django.core.exceptions import ValidationError

from pretalx.event.validators.organiser import check_access_permissions
from tests.factories import EventFactory, TeamFactory, UserFactory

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


def test_U024_BB_06(organiser):
    _team(organiser)
    assert check_access_permissions(organiser) == []


@pytest.mark.parametrize(
    "members, flags",
    [(1, {"can_change_teams": False}), (1, {"can_change_teams": False}), (0, {})],
    ids=["U024-BB-04", "U024-BB-07", "U024-BB-08"],
)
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
