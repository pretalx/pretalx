# Bộ kiểm thử Hộp đen hợp nhất — V2-054 (`SessionMiddleware.process_response`)

- **File nguồn:** `src/pretalx/common/middleware/domains.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_054_SessionMiddleware_process_response.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `response.status_code` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 499, 500, 501 (mốc 500).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.session`, `cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng`, `session.accessed`, `session.modified / SESSION_SAVE_EVERY_REQUEST`, `get_expire_at_browser_close()`, `session.save()`, `request.scheme`, `request.host (cookie domain)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.session` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có session hợp lệ (accessed/modified/is_empty) | P2: request không có session (AttributeError) | Không có biên số – chỉ phân hoạch |
| `cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có cookie & session rỗng; P2: không cookie & rỗng; P3: session không rỗng | - | Không có biên số – chỉ phân hoạch |
| `session.accessed` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False | - | Không có biên số – chỉ phân hoạch |
| `session.modified / SESSION_SAVE_EVERY_REQUEST` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: modified=True; P2: modified=False & SAVE_EVERY_REQUEST=True; P3: cả hai False | - | Không có biên số – chỉ phân hoạch |
| `get_expire_at_browser_close()` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False (cookie có max_age/expires); P2: True (cookie phiên) | - | Không có biên số – chỉ phân hoạch |
| `response.status_code` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: != 500 (lưu session); P2: == 500 (bỏ qua lưu) | - | 499, 500, 501 (mốc 500) |
| `session.save()` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | P1: lưu thành công; P2: ném UpdateError -> create() | - | Không có biên số – chỉ phân hoạch |
| `request.scheme` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: https (secure=True); P2: http (secure=False) | - | Không có biên số – chỉ phân hoạch |
| `request.host (cookie domain)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: host không có dấu chấm -> None; P2: host == domain mặc định -> SESSION_COOKIE_DOMAIN; P3: custom domain -> None | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U072-BB-01` | Phân hoạch | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P1; session.modified / SESSION_SAVE_EVERY_REQUEST: P1; get_expire_at_browser_close(): P1; response.status_code: P1; session.save(): P1; request.scheme: P1; request.host (cookie domain): P2 | session có dữ liệu, accessed=True, modified=True, get_expiry_age()=1209600, expire_at_browser_close=False; request https, Host = SITE_NETLOC (pretalx.example.com) | response=HttpResponse(status=200) | Header Vary chứa 'Cookie'; session.save() được gọi; Set-Cookie pretalx_session=<session_key>; Max-Age=1209600; có Expires; Secure; Domain=SESSION_COOKIE_DOMAIN; SameSite=SESSION_COOKIE_SAMESITE | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-02` | Phân hoạch | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P2; session.accessed: P2; session.modified / SESSION_SAVE_EVERY_REQUEST: P3 | không có cookie pretalx_session; session rỗng, accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=False | response 200 | Response không có Set-Cookie và không có header Vary; session.save không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-03` | Phân hoạch | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P2; session.modified / SESSION_SAVE_EVERY_REQUEST: P2; get_expire_at_browser_close(): P2; response.status_code: P1; session.save(): P2; request.scheme: P2; request.host (cookie domain): P1 | session không rỗng (có session_key, chưa load) accessed=False, modified=False, SESSION_SAVE_EVERY_REQUEST=True, set_expiry(0) (expire_at_browser_close=True); mock session.save ném UpdateError; request http, Host 'localhost' | response 200 | Không thêm Vary; session.create() được gọi sau UpdateError; Set-Cookie pretalx_session=<session_key mới>, không có Max-Age và Expires (cookie phiên), không có cờ Secure, không có thuộc tính Domain | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-04` | Phân hoạch | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P1 | request.COOKIES={'pretalx_session':'abc'}; session rỗng | response 200 | response.cookies['pretalx_session'] bị xoá (max-age=0, expires 1970); trả về ngay, không có Vary: Cookie, session.save không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-05` | Phân hoạch | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P1; session.modified / SESSION_SAVE_EVERY_REQUEST: P1; get_expire_at_browser_close(): P1; response.status_code: P1; session.save(): P1; request.scheme: P1; request.host (cookie domain): P3 | Host 'talks.custom.org' (khác SITE_NETLOC); SESSION_COOKIE_DOMAIN='.example.com'; session có dữ liệu, accessed=True, modified=True; request https | response 200 | session.save() được gọi; Set-Cookie pretalx_session có Secure nhưng KHÔNG có thuộc tính Domain (get_cookie_domain trả None) | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-06` | Phân hoạch | request.session: P1; cookie SESSION_COOKIE_NAME trong request.COOKIES + session rỗng: P3; session.accessed: P1; session.modified / SESSION_SAVE_EVERY_REQUEST: P1; response.status_code: P2 | session có dữ liệu, accessed=True, modified=True | response status=500 | Header Vary chứa 'Cookie'; session.save() KHÔNG được gọi; không có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-07` | Phân hoạch | request.session: P2 | request không có thuộc tính session (bỏ qua SessionMiddleware.process_request) | response=HttpResponse(status=200) | Trả về chính response, không có Set-Cookie, không thêm Vary | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-08` | Biên | response.status_code: 500 | session có dữ liệu, modified=True | response status=500 | session.save() KHÔNG được gọi; không có Set-Cookie; (Vary: Cookie nếu accessed) | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-09` | Cận biên | response.status_code: 499 | session có dữ liệu, modified=True | response status=499 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
| `U072-BB-10` | Cận biên | response.status_code: 501 | session có dữ liệu, modified=True | response status=501 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | **Pass** |
