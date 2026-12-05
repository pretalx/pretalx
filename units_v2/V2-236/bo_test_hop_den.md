# Bộ kiểm thử Hộp đen hợp nhất — V2-236 (`url_info`)

- **File nguồn:** `src/pretalx/common/context_processors.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_236_url_info.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `request.resolver_match` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `namespaces` giao `{"orga", "plugins"}`: 0 (biên) vs 1 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user.is_anonymous`, `request.path_info (khi qua điều kiện if)`, ``request.path_info` (khi qua điều kiện `if`)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.resolver_match` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: khác None và namespaces có 'orga' hoặc 'plugins'; P2: khác None và namespaces không giao {'orga', 'plugins'}; P3: None | không có | số phần tử `namespaces` giao `{"orga", "plugins"}`: 0 (biên) vs 1 (cận biên) |
| `request.user.is_anonymous` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False (đã đăng nhập); P2: True (ẩn danh) | không có | Không có biên số – chỉ phân hoạch |
| `request.path_info (khi qua điều kiện if)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: đường dẫn resolve được → {'url_name': <tên>}; P2: đường dẫn gây Http404 → {'url_name': ''} | không có | không có biên số – chỉ phân hoạch |
| ``request.path_info` (khi qua điều kiện `if`)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-236-BB-01` | Phân hoạch | resolver_match: P1 (orga); is_anonymous: P1; path_info: P1 | resolve trả về url_name='event.dashboard' | url_info(request) | {'url_name': 'event.dashboard'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-02` | Phân hoạch | resolver_match: P1 (plugins); is_anonymous: P1; path_info: P2 | resolve ném Http404 | url_info(request) | {'url_name': ''} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-03` | Phân hoạch | resolver_match: P2 (cfp); is_anonymous: P1 | namespaces=['cfp'] | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-04` | Phân hoạch | resolver_match: P3 (None); is_anonymous: P1 | resolver_match=None | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BB-05` | Phân hoạch | resolver_match: P1 (orga); is_anonymous: P2 (True) | user.is_anonymous=True | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-01` | Biên | len(namespaces) = 0 ([]) | user.is_anonymous=False | url_info(request) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-02` | Cận biên | len(namespaces ∩ {'orga','plugins'}) = 1 (['orga']) | user.is_anonymous=False; resolve trả 'dashboard' | url_info(request) | {'url_name': 'dashboard'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-236-BVA-03` | Cận biên | len(namespaces ∩ {'orga','plugins'}) = 2 (['orga', 'plugins']) | user.is_anonymous=False; resolve trả 'plugin.settings' | url_info(request) | {'url_name': 'plugin.settings'} | Đúng như kết quả mong đợi | **Pass** |
