"""V2-297 · can_change_event_settings — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event import rules as event_rules
from pretalx.event.rules import can_change_event_settings


def test_V2_297_C2_branch_L23_true_guard_returns_false(monkeypatch):
    """Nhánh C2 #1: L23→L24 (Đúng: thiếu event/obj/user hoặc user ẩn danh -> False)."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)

    assert can_change_event_settings(SimpleNamespace(is_anonymous=True), SimpleNamespace(event=object())) is False
    assert can_change_event_settings(SimpleNamespace(is_anonymous=False), SimpleNamespace()) is False
    perm_mock.assert_not_called()


def test_V2_297_C2_branch_L23_false_delegates_to_check_team_permission(monkeypatch):
    """Nhánh C2 #2: L23→L25 (Sai: đủ điều kiện -> gọi check_team_permission)."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)
    ev = SimpleNamespace(slug="e1")
    user = SimpleNamespace(is_anonymous=False)

    assert can_change_event_settings(user, SimpleNamespace(event=ev)) is True
    perm_mock.assert_called_once_with(user, ev, "can_change_event_settings")
