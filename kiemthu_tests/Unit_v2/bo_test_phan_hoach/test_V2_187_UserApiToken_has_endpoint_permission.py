# Biến đầu vào được kiểm thử: `endpoint`, `method`, `self.endpoints[endpoint]`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-187 · UserApiToken.has_endpoint_permission — Bộ test Phân hoạch."""

from types import SimpleNamespace

from pretalx.person.models.auth_token import UserApiToken


def _token(endpoints):
    return SimpleNamespace(endpoints=endpoints)


def test_V2_187_BB_01_partial_update_allowed_via_update():
    token = _token({"submissions": ["update"]})
    assert UserApiToken.has_endpoint_permission(token, "submissions", "partial_update") is True


def test_V2_187_BB_02_partial_update_denied_without_update():
    token = _token({"submissions": ["list"]})
    assert UserApiToken.has_endpoint_permission(token, "submissions", "partial_update") is False


def test_V2_187_BB_03_standard_permission_allowed():
    token = _token({"submissions": ["list", "retrieve"]})
    assert UserApiToken.has_endpoint_permission(token, "submissions", "retrieve") is True


def test_V2_187_BB_04_standard_permission_denied():
    token = _token({"submissions": ["list"]})
    assert UserApiToken.has_endpoint_permission(token, "submissions", "destroy") is False


def test_V2_187_BB_05_custom_action_allowed_via_actions():
    token = _token({"submissions": ["actions"]})
    assert UserApiToken.has_endpoint_permission(token, "submissions", "custom_action") is True


def test_V2_187_BB_06_custom_action_denied_without_actions():
    token = _token({"submissions": ["list"]})
    assert UserApiToken.has_endpoint_permission(token, "submissions", "custom_action") is False


def test_V2_187_BB_07_missing_endpoint_returns_false():
    token = _token({"events": ["list"]})
    assert UserApiToken.has_endpoint_permission(token, "submissions", "list") is False
