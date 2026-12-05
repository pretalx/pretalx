# Bộ kiểm thử Hộp đen hợp nhất — V2-109 (`get_event_access_user`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_109_get_event_access_user.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.event_access_user`, `request.user.is_authenticated`, `request.is_orga_url`, `request.resolver_match.view_name`, `parent_session_key trong request.session`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.event_access_user` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: đã cache (User hoặc None); P2: chưa cache (không có thuộc tính) | — | không có biên |
| `request.user.is_authenticated` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: False; P2: True | — | không có biên (bool) |
| `request.is_orga_url` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: False/không có; P2: True | — | không có biên (bool) |
| `request.resolver_match.view_name` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: ∈ EVENT_ACCESS_VIEWS; P2: ∉ EVENT_ACCESS_VIEWS hoặc None | — | không có biên |
| `parent_session_key trong request.session` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: không có (None); P2: có key, phiên cha hợp lệ & user đã xác thực; P3: có key, user chưa xác thực; P4: có key, phiên cha ném ngoại lệ | — | không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-109-BB-01` | Phân hoạch | event_access_user: P1 (đã cache) | request.event_access_user = cached_user (và None) | get_event_access_user(request) | Trả về đúng giá trị đã cache và không truy cập session | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-02` | Phân hoạch | event_access_user: P2; user.is_authenticated: P2 (True) | request.user.is_authenticated = True | get_event_access_user(request) | Trả về None và gán request.event_access_user = None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-03` | Phân hoạch | event_access_user: P2; is_orga_url: P2 (True) | is_authenticated=False, is_orga_url=True, view_name hợp lệ, có session key | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-04` | Phân hoạch | event_access_user: P2; view_name: P2 (∉ EVENT_ACCESS_VIEWS) | view_name='cfp:start' | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-05` | Phân hoạch | event_access_user: P2; parent_session_key: P1 (None) | view_name='agenda:schedule', session không có khóa | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-06` | Phân hoạch | event_access_user: P2; parent_session_key: P2 (hợp lệ) | SessionStore.load() trả về data, get_user trả về parent_user, không hết hạn | get_event_access_user(request) | Trả về parent_user và gán request.event_access_user = parent_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-07` | Phân hoạch | event_access_user: P2; parent_session_key: P3 (user chưa xác thực) | get_user trả về user có is_authenticated=False | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-08` | Phân hoạch | event_access_user: P2; parent_session_key: P4 (phiên hết hạn/lỗi) | assert_session_not_expired ném RuntimeError('expired') | get_event_access_user(request) | Bắt ngoại lệ; trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
