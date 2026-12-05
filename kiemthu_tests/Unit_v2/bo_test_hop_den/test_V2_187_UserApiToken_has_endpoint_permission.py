"""V2-187 (UserApiToken.has_endpoint_permission) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): endpoint, method, self.endpoints[endpoint]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
