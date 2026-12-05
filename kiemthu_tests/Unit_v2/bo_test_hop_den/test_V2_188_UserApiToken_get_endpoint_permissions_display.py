"""V2-188 (UserApiToken.get_endpoint_permissions_display) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.endpoints
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from pretalx.person.models.auth_token import PERMISSION_CHOICES, UserApiToken

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

LABELS = {key: str(label) for key, label in PERMISSION_CHOICES}

def test_V2_188_BB_01_empty_endpoints():
    token = SimpleNamespace(endpoints={})
    assert UserApiToken.get_endpoint_permissions_display(token) == []

def test_V2_188_BB_02_valid_endpoints_ordered():
    token = SimpleNamespace(endpoints={"events": ["update", "list"], "teams": ["retrieve"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == [
        ("/teams", [LABELS["retrieve"]]),
        ("/events", [LABELS["list"], LABELS["update"]]),
    ]

def test_V2_188_BB_03_endpoints_with_empty_permission_lists():
    token = SimpleNamespace(endpoints={"events": [], "submissions": []})
    assert UserApiToken.get_endpoint_permissions_display(token) == []

def test_V2_188_BB_04_unknown_endpoint_ignored():
    token = SimpleNamespace(endpoints={"unknown-endpoint": ["list"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == []

def test_V2_188_BB_05_unknown_permission_produces_empty_labels():
    token = SimpleNamespace(endpoints={"events": ["invalid_perm"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == [("/events", [])]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def test_V2_188_BB_06_zero_endpoints():
    token = SimpleNamespace(endpoints={})
    assert UserApiToken.get_endpoint_permissions_display(token) == []

def test_V2_188_BB_07_zero_permissions_on_endpoint():
    token = SimpleNamespace(endpoints={"events": []})
    assert UserApiToken.get_endpoint_permissions_display(token) == []

def test_V2_188_BB_08_one_endpoint_one_permission():
    token = SimpleNamespace(endpoints={"events": ["list"]})
    assert UserApiToken.get_endpoint_permissions_display(token) == [
        ("/events", [LABELS["list"]])
    ]

def test_V2_188_BB_09_two_endpoints_two_permissions_each():
    token = SimpleNamespace(
        endpoints={"teams": ["list", "create"], "events": ["retrieve", "destroy"]}
    )
    assert UserApiToken.get_endpoint_permissions_display(token) == [
        ("/teams", [LABELS["list"], LABELS["create"]]),
        ("/events", [LABELS["retrieve"], LABELS["destroy"]]),
    ]
