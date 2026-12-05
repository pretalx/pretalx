# U283 (can_change_any_organiser_settings) — Bộ test Phân hoạch
from types import SimpleNamespace as NS
import pytest
from pretalx.event.rules import can_change_any_organiser_settings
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


A, B = NS(can_change_organiser_settings=False), NS(can_change_organiser_settings=True)


@pytest.mark.parametrize('admin, teams, obj, expected', [(True, [], None, True), (False, [A, B], NS(), True), (False, [A], NS(), False)], ids=['U283-BB-01', 'U283-BB-02', 'U283-BB-03'])
def test_can_change_any_organiser_settings(admin, teams, obj, expected):
    user = NS(is_administrator=admin, cached_teams=teams)
    assert bool(can_change_any_organiser_settings(user, obj)) is expected
