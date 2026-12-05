"""V2-297 (can_change_event_settings) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user, obj
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
