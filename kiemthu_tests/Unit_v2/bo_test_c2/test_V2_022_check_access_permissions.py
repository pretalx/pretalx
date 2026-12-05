# U024 (check_access_permissions) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.event.validators.organiser import check_access_permissions


pytestmark = pytest.mark.unit

class _TeamQuery:
    def __init__(self, teams):
        self._teams = list(teams)
        self.excluded_pk = None

    def all(self):
        return self

    def annotate(self, **kwargs):
        return self

    def filter(self, **kwargs):
        return self

    def prefetch_related(self, *args):
        return self

    def exclude(self, pk=None):
        self.excluded_pk = pk
        self._teams = [t for t in self._teams if t.pk != pk]
        return self

    def __iter__(self):
        return iter(self._teams)

class _Rel:
    def __init__(self, items):
        self._items = list(items)

    def all(self):
        return list(self._items)

def _team(
    *,
    pk=1,
    can_change_teams=False,
    can_create_events=False,
    can_change_organiser_settings=False,
    can_change_event_settings=False,
    all_events=False,
    limit_events=(),
):
    return SimpleNamespace(
        pk=pk,
        can_change_teams=can_change_teams,
        can_create_events=can_create_events,
        can_change_organiser_settings=can_change_organiser_settings,
        can_change_event_settings=can_change_event_settings,
        all_events=all_events,
        limit_events=_Rel(limit_events),
    )

def _organiser(teams, events=()):
    return SimpleNamespace(
        teams=_TeamQuery(teams),
        events=_Rel(events),
    )


def test_check_access_permissions_raises_when_no_team_can_change_teams():
    excluded = _team(pk=1, can_change_teams=True)
    remaining = _team(pk=2, can_change_teams=False)
    organiser = _organiser([excluded, remaining])

    with pytest.raises(ValidationError):
        check_access_permissions(organiser, exclude_team=excluded)


def test_check_access_permissions_raises_when_event_has_no_covering_team():
    event = SimpleNamespace(name="Conf")
    team = _team(pk=1, can_change_teams=True, all_events=False, limit_events=[])
    organiser = _organiser([team], events=[event])

    with pytest.raises(ValidationError) as exc_info:
        check_access_permissions(organiser)

    assert "Conf" in str(exc_info.value)


def test_check_access_permissions_collects_soft_warnings():
    event = SimpleNamespace(name="Conf")
    team = _team(
        pk=1,
        can_change_teams=True,
        can_create_events=False,
        can_change_organiser_settings=False,
        can_change_event_settings=False,
        all_events=False,
        limit_events=[event],
    )
    organiser = _organiser([team], events=[event])

    warnings = check_access_permissions(organiser)

    codes = [code for code, _msg in warnings]
    assert codes == [
        "no_can_create_events",
        "no_can_change_organiser_settings",
        "no_can_change_event_settings",
    ]


def test_check_access_permissions_returns_empty_warnings_when_fully_covered():
    event = SimpleNamespace(name="Conf")
    team = _team(
        pk=1,
        can_change_teams=True,
        can_create_events=True,
        can_change_organiser_settings=True,
        can_change_event_settings=True,
        all_events=True,
    )
    organiser = _organiser([team], events=[event])

    assert check_access_permissions(organiser) == []
