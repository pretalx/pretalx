# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-188` (`UserApiToken.get_endpoint_permissions_display`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/models/auth_token.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số endpoint trong từ điển quyền (self.endpoints) | Số lượng phần tử (bước nhảy 1) | 2 endpoint | 0 (không thể < 0), 1, 2 |
| Số mã quyền trên một endpoint (self.endpoints[endpoint]) | Số lượng phần tử (bước nhảy 1) | 2 quyền | 0 (không thể < 0, bỏ qua endpoint), 1, 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số endpoint trong từ điển quyền (self.endpoints) | P1: Rỗng (0 endpoint → trả về []); P2: Có từ 1 endpoint hợp lệ nằm trong ENDPOINTS trở lên | P3: Chứa tên endpoint không nằm trong ENDPOINTS (bị bỏ qua) |
| Số mã quyền trên một endpoint (self.endpoints[endpoint]) | P1: Danh sách rỗng (0 quyền → bỏ qua endpoint); P2: Danh sách có từ 1 mã quyền hợp lệ thuộc PERMISSION_CHOICES trở lên | P3: Danh sách chứa mã quyền lạ không thuộc PERMISSION_CHOICES (không sinh nhãn cho mã đó) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-188-BB-01` | Phân hoạch | self.endpoints: P1 | self.endpoints = {} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-02` | Phân hoạch | self.endpoints: P2 | self.endpoints = {"events": ["update", "list"], "teams": ["retrieve"]} | get_endpoint_permissions_display() | [("/teams", [str(label_retrieve)]), ("/events", [str(label_list), str(label_update)])] (theo thứ tự ENDPOINTS và PERMISSION_CHOICES) | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-03` | Phân hoạch | self.endpoints: P3 (quyền rỗng) | self.endpoints = {"events": [], "submissions": []} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-04` | Phân hoạch | self.endpoints: endpoint lạ | self.endpoints = {"unknown-endpoint": ["list"]} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-05` | Phân hoạch | self.endpoints: mã quyền lạ | self.endpoints = {"events": ["invalid_perm"]} | get_endpoint_permissions_display() | [("/events", [])] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-06` | Biên | len(self.endpoints) == 0 (min) | self.endpoints = {} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-07` | Biên | len(self.endpoints["events"]) == 0 (min) | self.endpoints = {"events": []} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-08` | Cận biên | len(self.endpoints) == 1, len(permissions) == 1 (min+1) | self.endpoints = {"events": ["list"]} | get_endpoint_permissions_display() | [("/events", [str(label_list)])] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-09` | Cận biên | len(self.endpoints) == 2, len(permissions) == 2 | self.endpoints = {"teams": ["list", "create"], "events": ["retrieve", "destroy"]} | get_endpoint_permissions_display() | [("/teams", [str(label_list), str(label_create)]), ("/events", [str(label_retrieve), str(label_destroy)])] | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_188_UserApiToken_get_endpoint_permissions_display.py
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
```
