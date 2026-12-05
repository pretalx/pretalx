# V2-188 · `UserApiToken.get_endpoint_permissions_display` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 170–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.endpoints``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.endpoints``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.endpoints` | P1: `{}` (rỗng) → `[]`; P2: chứa endpoint ∈ `ENDPOINTS` với danh sách quyền hợp lệ ∈ `PERMISSION_CHOICES` → trả về `(f"/{endpoint}", [str(label), ...])` đúng thứ tự `ENDPOINTS` và `PERMISSION_CHOICES`; P3: chứa endpoint ∈ `ENDPOINTS` với danh sách quyền rỗng `[]` → bỏ qua | P4: chứa endpoint ∉ `ENDPOINTS` → bỏ qua; P5: endpoint ∈ `ENDPOINTS` có mã quyền không thuộc `PERMISSION_CHOICES` → trả về `(f"/{endpoint}", [])` | số endpoint có quyền: `0`, `1`, `2`; số quyền trên một endpoint: `0` (bỏ qua) vs `1` (đưa vào kết quả) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-188-BB-01 | `self.endpoints`: P1 | `self.endpoints = {}` | `get_endpoint_permissions_display()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-02 | `self.endpoints`: P2 | `self.endpoints = {"events": ["update", "list"], "teams": ["retrieve"]}` | `get_endpoint_permissions_display()` | `[("/teams", [str(label_retrieve)]), ("/events", [str(label_list), str(label_update)])]` (theo thứ tự `ENDPOINTS` và `PERMISSION_CHOICES`) | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-03 | `self.endpoints`: P3 | `self.endpoints = {"events": [], "submissions": []}` | `get_endpoint_permissions_display()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-04 | `self.endpoints`: P4 | `self.endpoints = {"unknown-endpoint": ["list"]}` | `get_endpoint_permissions_display()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-188-BB-05 | `self.endpoints`: P5 | `self.endpoints = {"events": ["invalid_perm"]}` | `get_endpoint_permissions_display()` | `[("/events", [])]` | Đúng như kết quả mong đợi | Pass |
