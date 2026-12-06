# Kiểm thử Hộp đen hợp nhất — V2-054 (`SessionMiddleware.process_response`)

- **File nguồn:** `src/pretalx/common/middleware/domains.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_054_SessionMiddleware_process_response.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã trạng thái phản hồi (response.status_code) | Số nguyên (bước nhảy 1) | 200 | 499, 500, 501 (mốc 500) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Phiên của request (request.session), Cookie phiên trong request, Trạng thái phiên rỗng (is_empty), Phiên đã truy cập (accessed), Phiên đã chỉnh sửa (modified), Cấu hình lưu mỗi request (SESSION_SAVE_EVERY_REQUEST), Hết hạn khi đóng trình duyệt, Kết quả lưu phiên (session.save), Giao thức request (scheme), Tên miền request (host).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Phiên của request (request.session) | P1: có phiên hợp lệ | P2: không có thuộc tính session (AttributeError) |
| Cookie phiên trong request | P1: có cookie SESSION_COOKIE_NAME; P2: không có cookie | — |
| Trạng thái phiên rỗng (is_empty) | P1: rỗng (True); P2: không rỗng (False) | — |
| Phiên đã truy cập (session.accessed) | P1: True (thêm Vary: Cookie); P2: False | — |
| Phiên đã chỉnh sửa (session.modified) | P1: True; P2: False | — |
| Cấu hình lưu mỗi request (SESSION_SAVE_EVERY_REQUEST) | P1: True; P2: False | — |
| Hết hạn khi đóng trình duyệt (get_expire_at_browser_close) | P1: False (đặt max_age và expires); P2: True (cookie phiên) | — |
| Mã trạng thái phản hồi (response.status_code) | P1: khác 500 (lưu phiên); P2: bằng 500 (bỏ qua lưu) | — |
| Kết quả lưu phiên (session.save) | P1: lưu thành công; P2: gặp UpdateError rồi gọi create() | — |
| Giao thức request (request.scheme) | P1: https (secure=True); P2: http (secure=False) | — |
| Tên miền request (request.host) | P1: không có dấu chấm (domain=None); P2: trùng tên miền mặc định (dùng SESSION_COOKIE_DOMAIN); P3: tên miền tùy chỉnh (domain=None) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-054-BB-01` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P1; modified: P1; SAVE_EVERY_REQUEST: P2; expire_at_browser_close: P1; status_code: P1; session.save: P1; scheme: P1; host: P2 | session có dữ liệu, accessed=True, modified=True, get_expiry_age()=1209600, expire_at_browser_close=False; request https, Host = SITE_NETLOC (pretalx.example.com) | response=HttpResponse(status=200) | Header Vary chứa 'Cookie'; session.save() được gọi; Set-Cookie pretalx_session=<session_key>; Max-Age=1209600; có Expires; Secure; Domain=SESSION_COOKIE_DOMAIN; SameSite=SESSION_COOKIE_SAMESITE | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-02` | Phân hoạch | request.session: P1; cookie phiên: P2; is_empty: P1; accessed: P2; modified: P2; SAVE_EVERY_REQUEST: P2 | không có cookie pretalx_session; session rỗng, accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=False | response 200 | Response không có Set-Cookie và không có header Vary; session.save không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-03` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P2; modified: P2; SAVE_EVERY_REQUEST: P1; expire_at_browser_close: P2; status_code: P1; session.save: P2; scheme: P2; host: P1 | session không rỗng (có session_key, chưa load) accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=True, set_expiry(0) (expire_at_browser_close=True); mock session.save ném UpdateError; request http, Host 'localhost' | response 200 | Không thêm Vary; session.create() được gọi sau UpdateError; Set-Cookie pretalx_session=<session_key mới>, không có Max-Age và Expires (cookie phiên), không có cờ Secure, không có thuộc tính Domain | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-04` | Phân hoạch | request.session: P1; cookie phiên: P1; is_empty: P1 | request.COOKIES={'pretalx_session':'abc'}; session rỗng | response 200 | response.cookies['pretalx_session'] bị xoá (max-age=0, expires 1970); trả về ngay, không có Vary: Cookie, session.save không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-05` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P1; modified: P1; expire_at_browser_close: P1; status_code: P1; session.save: P1; scheme: P1; host: P3 | Host 'talks.custom.org' (khác SITE_NETLOC); SESSION_COOKIE_DOMAIN='.example.com'; session có dữ liệu, accessed=True, modified=True; request https | response 200 | session.save() được gọi; Set-Cookie pretalx_session có Secure nhưng KHÔNG có thuộc tính Domain (get_cookie_domain trả None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-06` | Phân hoạch | request.session: P1; is_empty: P2; accessed: P1; modified: P1; status_code: P2 | session có dữ liệu, accessed=True, modified=True | response status=500 | Header Vary chứa 'Cookie'; session.save() KHÔNG được gọi; không có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-07` | Phân hoạch | request.session: P2 | request không có thuộc tính session (bỏ qua SessionMiddleware.process_request) | response=HttpResponse(status=200) | Trả về chính response, không có Set-Cookie, không thêm Vary | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-08` | Biên | response.status_code = 500 | session có dữ liệu, modified=True | response status=500 | session.save() KHÔNG được gọi; không có Set-Cookie; (Vary: Cookie nếu accessed) | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-09` | Cận biên | response.status_code = 499 | session có dữ liệu, modified=True | response status=499 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
| `V2-054-BB-10` | Cận biên | response.status_code = 501 | session có dữ liệu, modified=True | response status=501 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
