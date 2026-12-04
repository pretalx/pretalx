from types import SimpleNamespace as NS

import pytest

from pretalx.event.rules import can_change_any_organiser_settings

A, B = NS(can_change_organiser_settings=False), NS(can_change_organiser_settings=True)


@pytest.mark.parametrize(
    "admin, teams, obj, expected",
    [
        (True, [], None, True),
        (False, [A, B], NS(), True),
        (False, [A], NS(), False),
        (False, [], NS(), False),
        (False, [B], NS(), True),
    ],
    ids=[f"U283-BB-{i:02d}" for i in range(1, 6)],
)
def test_can_change_any_organiser_settings(admin, teams, obj, expected):
    user = NS(is_administrator=admin, cached_teams=teams)
    assert bool(can_change_any_organiser_settings(user, obj)) is expected
