# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-187` (`UserApiToken.has_endpoint_permission`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/auth_token.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_187_UserApiToken_has_endpoint_permission.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Endpoint | P1: tồn tại trong self.endpoints; P2: không tồn tại trong self.endpoints | không có |
| Method | P1: "partial_update" → quy về "update"; P2: ∈ PERMISSION_CHOICES ("list", "retrieve", "create", "update", "destroy", "actions"); P3: không thuộc PERMISSION_CHOICES → quy về "actions" | không có |
| Self.endpoints[endpoint] | P1: chứa quyền sau khi chuẩn hóa → True; P2: không chứa quyền sau khi chuẩn hóa (hoặc rỗng) → False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-187-BB-01` | Phân hoạch | endpoint: P1; method: P1; self.endpoints[endpoint]: P1 | self.endpoints = {"submissions": ["update"]} | has_endpoint_permission("submissions", "partial_update") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-02` | Phân hoạch | endpoint: P1; method: P1; self.endpoints[endpoint]: P2 | self.endpoints = {"submissions": ["list"]} | has_endpoint_permission("submissions", "partial_update") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-03` | Phân hoạch | endpoint: P1; method: P2; self.endpoints[endpoint]: P1 | self.endpoints = {"submissions": ["list", "retrieve"]} | has_endpoint_permission("submissions", "retrieve") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-04` | Phân hoạch | endpoint: P1; method: P2; self.endpoints[endpoint]: P2 | self.endpoints = {"submissions": ["list"]} | has_endpoint_permission("submissions", "destroy") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-05` | Phân hoạch | endpoint: P1; method: P3; self.endpoints[endpoint]: P1 | self.endpoints = {"submissions": ["actions"]} | has_endpoint_permission("submissions", "custom_action") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-06` | Phân hoạch | endpoint: P1; method: P3; self.endpoints[endpoint]: P2 | self.endpoints = {"submissions": ["list"]} | has_endpoint_permission("submissions", "custom_action") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-07` | Phân hoạch | endpoint: P2; method: P2 | self.endpoints = {"events": ["list"]} | has_endpoint_permission("submissions", "list") | False | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_187_UserApiToken_has_endpoint_permission.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_187_UserApiToken_has_endpoint_permission.py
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
```
