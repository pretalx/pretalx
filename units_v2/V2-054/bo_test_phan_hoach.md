# U072 · `SessionMiddleware.process_response` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/domains.py` (dòng 29–69)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U072_SessionMiddleware_process_response.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `response.status_code`, `request.session`, `cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng`, `session.accessed`, `session.modified / SESSION_SAVE_EVERY_REQUEST`, `get_expire_at_browser_close()`, `session.save()`, `request.scheme`, `request.host (cookie domain)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`response.status_code`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.session | P1: có session hợp lệ (accessed/modified/is_empty) | P2: request không có session (AttributeError) | không có biên số – chỉ phân hoạch |
| cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng | P1: có cookie & session rỗng; P2: không cookie & rỗng; P3: session không rỗng | - | không có biên số – chỉ phân hoạch |
| session.accessed | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| session.modified / SESSION_SAVE_EVERY_REQUEST | P1: modified=True; P2: modified=False & SAVE_EVERY_REQUEST=True; P3: cả hai False | - | không có biên số – chỉ phân hoạch |
| get_expire_at_browser_close() | P1: False (cookie có max_age/expires); P2: True (cookie phiên) | - | không có biên số – chỉ phân hoạch |
| response.status_code | P1: != 500 (lưu session); P2: == 500 (bỏ qua lưu) | - | 499, 500, 501 (mốc 500) |
| session.save() | P1: lưu thành công; P2: ném UpdateError -> create() | - | không có biên số – chỉ phân hoạch |
| request.scheme | P1: https (secure=True); P2: http (secure=False) | - | không có biên số – chỉ phân hoạch |
| request.host (cookie domain) | P1: host không có dấu chấm -> None; P2: host == domain mặc định -> SESSION_COOKIE_DOMAIN; P3: custom domain -> None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U072-BB-01 | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P1; session.modified / SESSION_SAVE_EVERY_REQUEST: P1; get_expire_at_browser_close(): P1; response.status_code: P1; session.save(): P1; request.scheme: P1; request.host (cookie domain): P2 | session có dữ liệu, accessed=True, modified=True, get_expiry_age()=1209600, expire_at_browser_close=False; request https, Host = SITE_NETLOC (pretalx.example.com) | response=HttpResponse(status=200) | Header Vary chứa 'Cookie'; session.save() được gọi; Set-Cookie pretalx_session=<session_key>; Max-Age=1209600; có Expires; Secure; Domain=SESSION_COOKIE_DOMAIN; SameSite=SESSION_COOKIE_SAMESITE | Đúng như kết quả mong đợi | Pass |
| U072-BB-02 | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P2; session.accessed: P2; session.modified / SESSION_SAVE_EVERY_REQUEST: P3 | không có cookie pretalx_session; session rỗng, accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=False | response 200 | Response không có Set-Cookie và không có header Vary; session.save không được gọi | Đúng như kết quả mong đợi | Pass |
| U072-BB-03 | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P2; session.modified / SESSION_SAVE_EVERY_REQUEST: P2; get_expire_at_browser_close(): P2; response.status_code: P1; session.save(): P2; request.scheme: P2; request.host (cookie domain): P1 | session không rỗng (có session_key, chưa load) accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=True, set_expiry(0) (expire_at_browser_close=True); mock session.save ném UpdateError; request http, Host 'localhost' | response 200 | Không thêm Vary; session.create() được gọi sau UpdateError; Set-Cookie pretalx_session=<session_key mới>, không có Max-Age và Expires (cookie phiên), không có cờ Secure, không có thuộc tính Domain | Đúng như kết quả mong đợi | Pass |
| U072-BB-04 | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P1 | request.COOKIES={'pretalx_session':'abc'}; session rỗng | response 200 | response.cookies['pretalx_session'] bị xoá (max-age=0, expires 1970); trả về ngay, không có Vary: Cookie, session.save không được gọi | Đúng như kết quả mong đợi | Pass |
| U072-BB-05 | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P1; session.modified / SESSION_SAVE_EVERY_REQUEST: P1; get_expire_at_browser_close(): P1; response.status_code: P1; session.save(): P1; request.scheme: P1; request.host (cookie domain): P3 | Host 'talks.custom.org' (khác SITE_NETLOC); SESSION_COOKIE_DOMAIN='.example.com'; session có dữ liệu, accessed=True, modified=True; request https | response 200 | session.save() được gọi; Set-Cookie pretalx_session có Secure nhưng KHÔNG có thuộc tính Domain (get_cookie_domain trả None) | Đúng như kết quả mong đợi | Pass |
| U072-BB-06 | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P1; session.modified / SESSION_SAVE_EVERY_REQUEST: P1; response.status_code: P2 | session có dữ liệu, accessed=True, modified=True | response status=500 | Header Vary chứa 'Cookie'; session.save() KHÔNG được gọi; không có Set-Cookie | Đúng như kết quả mong đợi | Pass |
| U072-BB-07 | request.session: P2 | request không có thuộc tính session (bỏ qua SessionMiddleware.process_request) | response=HttpResponse(status=200) | Trả về chính response, không có Set-Cookie, không thêm Vary | Đúng như kết quả mong đợi | Pass |
