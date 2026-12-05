# Bộ kiểm thử Hộp đen hợp nhất — V2-188 (`UserApiToken.get_endpoint_permissions_display`)

- **File nguồn:** `src/pretalx/person/models/auth_token.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.endpoints` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số endpoint có quyền: `0`, `1`, `2`; số quyền trên một endpoint: `0` (bỏ qua) vs `1` (đưa vào kết quả).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.endpoints` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: {} (rỗng) → []; P2: chứa endpoint ∈ ENDPOINTS với danh sách quyền hợp lệ ∈ PERMISSION_CHOICES → trả về (f"/{endpoint}", [str(label), ...]) đúng thứ tự ENDPOINTS và PERMISSION_CHOICES; P3: chứa endpoint ∈ ENDPOINTS với danh sách quyền rỗng [] → bỏ qua | P4: chứa endpoint ∉ ENDPOINTS → bỏ qua; P5: endpoint ∈ ENDPOINTS có mã quyền không thuộc PERMISSION_CHOICES → trả về (f"/{endpoint}", []) | số endpoint có quyền: `0`, `1`, `2`; số quyền trên một endpoint: `0` (bỏ qua) vs `1` (đưa vào kết quả) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-188-BB-01` | Phân hoạch | self.endpoints: P1 | self.endpoints = {} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-02` | Phân hoạch | self.endpoints: P2 | self.endpoints = {"events": ["update", "list"], "teams": ["retrieve"]} | get_endpoint_permissions_display() | [("/teams", [str(label_retrieve)]), ("/events", [str(label_list), str(label_update)])] (theo thứ tự ENDPOINTS và PERMISSION_CHOICES) | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-03` | Phân hoạch | self.endpoints: P3 | self.endpoints = {"events": [], "submissions": []} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-04` | Phân hoạch | self.endpoints: P4 | self.endpoints = {"unknown-endpoint": ["list"]} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-05` | Phân hoạch | self.endpoints: P5 | self.endpoints = {"events": ["invalid_perm"]} | get_endpoint_permissions_display() | [("/events", [])] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-06` | Biên | len(self.endpoints) == 0 (min) | self.endpoints = {} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-07` | Biên | len(self.endpoints["events"]) == 0 (min) | self.endpoints = {"events": []} | get_endpoint_permissions_display() | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-08` | Cận biên | len(self.endpoints) == 1, len(permissions) == 1 (min+1) | self.endpoints = {"events": ["list"]} | get_endpoint_permissions_display() | [("/events", [str(label_list)])] | Đúng như kết quả mong đợi | **Pass** |
| `V2-188-BB-09` | Cận biên | len(self.endpoints) == 2, len(permissions) == 2 | self.endpoints = {"teams": ["list", "create"], "events": ["retrieve", "destroy"]} | get_endpoint_permissions_display() | [("/teams", [str(label_list), str(label_create)]), ("/events", [str(label_retrieve), str(label_destroy)])] | Đúng như kết quả mong đợi | **Pass** |
