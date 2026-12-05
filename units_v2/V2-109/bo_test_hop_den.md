# Kiểm thử Hộp đen hợp nhất — V2-109 (`get_event_access_user`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_109_get_event_access_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.event_access_user | P1: đã cache (User hoặc None); P2: chưa cache (không có thuộc tính) | — |
| Request.user.is_authenticated | P1: False; P2: True | — |
| Request.is_orga_url | P1: False/không có; P2: True | — |
| Request.resolver_match.view_name | P1: ∈ EVENT_ACCESS_VIEWS; P2: ∉ EVENT_ACCESS_VIEWS hoặc None | — |
| Parent_session_key trong request.session | P1: không có (None); P2: có key, phiên cha hợp lệ & user đã xác thực; P3: có key, user chưa xác thực; P4: có key, phiên cha ném ngoại lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-109-BB-01` | Phân hoạch | event_access_user: P1 (đã cache) | request.event_access_user = cached_user (và None) | get_event_access_user(request) | Trả về đúng giá trị đã cache và không truy cập session | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-02` | Phân hoạch | event_access_user: P2; user.is_authenticated: P2 (True) | request.user.is_authenticated = True | get_event_access_user(request) | Trả về None và gán request.event_access_user = None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-03` | Phân hoạch | event_access_user: P2; is_orga_url: P2 (True) | is_authenticated=False, is_orga_url=True, view_name hợp lệ, có session key | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-04` | Phân hoạch | event_access_user: P2; view_name: P2 (∉ EVENT_ACCESS_VIEWS) | view_name='cfp:start' | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-05` | Phân hoạch | event_access_user: P2; parent_session_key: P1 (None) | view_name='agenda:schedule', session không có khóa | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-06` | Phân hoạch | event_access_user: P2; parent_session_key: P2 (hợp lệ) | SessionStore.load() trả về data, get_user trả về parent_user, không hết hạn | get_event_access_user(request) | Trả về parent_user và gán request.event_access_user = parent_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-07` | Phân hoạch | event_access_user: P2; parent_session_key: P3 (user chưa xác thực) | get_user trả về user có is_authenticated=False | get_event_access_user(request) | Trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
| `V2-109-BB-08` | Phân hoạch | event_access_user: P2; parent_session_key: P4 (phiên hết hạn/lỗi) | assert_session_not_expired ném RuntimeError('expired') | get_event_access_user(request) | Bắt ngoại lệ; trả về None và cache None | Đúng như kết quả mong đợi | **Pass** |
