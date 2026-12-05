"""V2-295 · Team.events — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event.models.organiser import Team


def test_V2_295_C2_branch_L194_true():
    """Nhánh C2 #1: L194→L195 (Đúng: self.all_events is True)."""
    org_events = MagicMock()
    org_events.all.return_value = ["org_ev"]
    team = SimpleNamespace(
        all_events=True,
        organiser=SimpleNamespace(events=org_events),
        limit_events=MagicMock(),
    )

    assert Team.events.func(team) == ["org_ev"]
    org_events.all.assert_called_once_with()


def test_V2_295_C2_branch_L194_false():
    """Nhánh C2 #2: L194→L196 (Sai: self.all_events is False)."""
    limit_events = MagicMock()
    limit_events.all.return_value = ["lim_ev"]
    team = SimpleNamespace(
        all_events=False,
        organiser=SimpleNamespace(events=MagicMock()),
        limit_events=limit_events,
    )

    assert Team.events.func(team) == ["lim_ev"]
    limit_events.all.assert_called_once_with()
