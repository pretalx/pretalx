# U283 (can_change_any_organiser_settings) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.event.rules import can_change_any_organiser_settings


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("is_admin", "teams", "expected"),
    (
        (True, [], True),
        (False, [SimpleNamespace(can_change_organiser_settings=True)], True),
        (False, [SimpleNamespace(can_change_organiser_settings=False)], False),
        (False, [], False),
    ),
)
def test_can_change_any_organiser_settings(is_admin, teams, expected):
    user = SimpleNamespace(is_administrator=is_admin, cached_teams=teams)

    assert can_change_any_organiser_settings(user, None) is expected
