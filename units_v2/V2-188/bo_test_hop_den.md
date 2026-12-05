# Kiểm thử Hộp đen hợp nhất — V2-188 (`UserApiToken.get_endpoint_permissions_display`)

- **File nguồn:** `src/pretalx/person/models/auth_token.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.endpoints | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | số endpoint có quyền: `0`, `1`, `2`; số quyền trên một endpoint: `0` (bỏ qua) vs `1` (đưa vào kết quả) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.endpoints | P1: {} (rỗng) → []; P2: chứa endpoint ∈ ENDPOINTS với danh sách quyền hợp lệ ∈ PERMISSION_CHOICES → trả về (f"/{endpoint}", [str(label), ...]) đúng thứ tự ENDPOINTS và PERMISSION_CHOICES; P3: chứa endpoint ∈ ENDPOINTS với danh sách quyền rỗng [] → bỏ qua | P4: chứa endpoint ∉ ENDPOINTS → bỏ qua; P5: endpoint ∈ ENDPOINTS có mã quyền không thuộc PERMISSION_CHOICES → trả về (f"/{endpoint}", []) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
