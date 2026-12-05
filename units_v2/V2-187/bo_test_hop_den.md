# Kiểm thử Hộp đen hợp nhất — V2-187 (`UserApiToken.has_endpoint_permission`)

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
