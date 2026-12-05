# U212 (user_teams_in_organiser) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('teams, filters, expected', [([], {}, []), ([T1], {}, [T1])], ids=['U212-BB-06', 'U212-BB-07'])
def test_user_teams_in_organiser(teams, filters, expected):
    assert user_teams_in_organiser(NS(cached_teams=teams), O, **filters) == expected
