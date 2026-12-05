# Bộ kiểm thử Hộp đen hợp nhất — V2-187 (`UserApiToken.has_endpoint_permission`)

- **File nguồn:** `src/pretalx/person/models/auth_token.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_187_UserApiToken_has_endpoint_permission.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `endpoint`, `method`, `self.endpoints[endpoint]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `endpoint` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: tồn tại trong self.endpoints; P2: không tồn tại trong self.endpoints | không có | không có biên số – chỉ phân hoạch |
| `method` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: "partial_update" → quy về "update"; P2: ∈ PERMISSION_CHOICES ("list", "retrieve", "create", "update", "destroy", "actions"); P3: không thuộc PERMISSION_CHOICES → quy về "actions" | không có | không có biên số – chỉ phân hoạch |
| `self.endpoints[endpoint]` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: chứa quyền sau khi chuẩn hóa → True; P2: không chứa quyền sau khi chuẩn hóa (hoặc rỗng) → False | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-187-BB-01` | Phân hoạch | endpoint: P1; method: P1; self.endpoints[endpoint]: P1 | self.endpoints = {"submissions": ["update"]} | has_endpoint_permission("submissions", "partial_update") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-02` | Phân hoạch | endpoint: P1; method: P1; self.endpoints[endpoint]: P2 | self.endpoints = {"submissions": ["list"]} | has_endpoint_permission("submissions", "partial_update") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-03` | Phân hoạch | endpoint: P1; method: P2; self.endpoints[endpoint]: P1 | self.endpoints = {"submissions": ["list", "retrieve"]} | has_endpoint_permission("submissions", "retrieve") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-04` | Phân hoạch | endpoint: P1; method: P2; self.endpoints[endpoint]: P2 | self.endpoints = {"submissions": ["list"]} | has_endpoint_permission("submissions", "destroy") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-05` | Phân hoạch | endpoint: P1; method: P3; self.endpoints[endpoint]: P1 | self.endpoints = {"submissions": ["actions"]} | has_endpoint_permission("submissions", "custom_action") | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-06` | Phân hoạch | endpoint: P1; method: P3; self.endpoints[endpoint]: P2 | self.endpoints = {"submissions": ["list"]} | has_endpoint_permission("submissions", "custom_action") | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-187-BB-07` | Phân hoạch | endpoint: P2; method: P2 | self.endpoints = {"events": ["list"]} | has_endpoint_permission("submissions", "list") | False | Đúng như kết quả mong đợi | **Pass** |
