# U212 (user_teams_in_organiser) — Bộ test Phân hoạch
from types import SimpleNamespace as NS
import pytest
from pretalx.event.domain.queries.team import user_teams_in_organiser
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


O, O2 = NS(pk=1), NS(pk=2)

T1 = NS(organiser_id=1, can_change_teams=True)

T2 = NS(organiser_id=2, can_change_teams=False)

T3 = NS(organiser_id=1, can_change_teams=False)


@pytest.mark.parametrize('teams, filters, expected', [([T1, T2], {}, [T1]), ([T1, T3], {'can_change_teams': True}, [T1]), ([T2], {'can_change_teams': True}, []), ([], {'can_change_teams': True}, [])], ids=['U212-BB-01', 'U212-BB-02', 'U212-BB-03', 'U212-BB-04'])
def test_user_teams_in_organiser(teams, filters, expected):
    assert user_teams_in_organiser(NS(cached_teams=teams), O, **filters) == expected


def test_U212_BB_05():
    with pytest.raises(AttributeError, match="khong_co"):
        user_teams_in_organiser(NS(cached_teams=[T1]), O, khong_co=True)
