# Biến đầu vào được kiểm thử: `user`, `obj`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-297 · can_change_event_settings — Bộ test Phân hoạch (Black-box)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event import rules as event_rules
from pretalx.event.rules import can_change_event_settings


def test_V2_297_BB_01_authenticated_user_with_permission(monkeypatch):
    """V2-297-BB-01: user xác thực có quyền -> True."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)
    ev = SimpleNamespace(slug="conf")
    user = SimpleNamespace(is_anonymous=False)

    assert can_change_event_settings(user, SimpleNamespace(event=ev)) is True
    perm_mock.assert_called_once_with(user, ev, "can_change_event_settings")


def test_V2_297_BB_02_authenticated_user_without_permission(monkeypatch):
    """V2-297-BB-02: user xác thực không có quyền -> False."""
    perm_mock = MagicMock(return_value=False)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)
    ev = SimpleNamespace(slug="conf")
    user = SimpleNamespace(is_anonymous=False)

    assert can_change_event_settings(user, SimpleNamespace(event=ev)) is False
    perm_mock.assert_called_once_with(user, ev, "can_change_event_settings")


def test_V2_297_BB_03_user_is_none(monkeypatch):
    """V2-297-BB-03: user là None -> False."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)

    assert can_change_event_settings(None, SimpleNamespace(event=SimpleNamespace())) is False
    perm_mock.assert_not_called()


def test_V2_297_BB_04_user_is_anonymous(monkeypatch):
    """V2-297-BB-04: user ẩn danh -> False."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)
    anon = SimpleNamespace(is_anonymous=True)

    assert can_change_event_settings(anon, SimpleNamespace(event=SimpleNamespace())) is False
    perm_mock.assert_not_called()


def test_V2_297_BB_05_obj_is_none(monkeypatch):
    """V2-297-BB-05: obj là None -> False."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)
    user = SimpleNamespace(is_anonymous=False)

    assert can_change_event_settings(user, None) is False
    perm_mock.assert_not_called()


def test_V2_297_BB_06_obj_without_event(monkeypatch):
    """V2-297-BB-06: obj.event là None -> False."""
    perm_mock = MagicMock(return_value=True)
    monkeypatch.setattr(event_rules, "check_team_permission", perm_mock)
    user = SimpleNamespace(is_anonymous=False)

    assert can_change_event_settings(user, SimpleNamespace(event=None)) is False
    perm_mock.assert_not_called()
