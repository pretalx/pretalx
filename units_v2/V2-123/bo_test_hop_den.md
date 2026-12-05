# Bộ kiểm thử Hộp đen hợp nhất — V2-123 (`UserForm.clean`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_123_UserForm_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `data (super().clean())`, `self._is_rate_limited()`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data (super().clean())` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: đủ login_email & login_password; P2: đủ register_email, register_password, register_name; P3: đủ cả đăng nhập lẫn đăng ký (ưu tiên đăng nhập) | P4: thiếu cả đăng nhập lẫn đăng ký (rỗng hoặc điền dở dang) → ValidationError(FIELDS_ERROR) | không có biên số – chỉ phân hoạch |
| `self._is_rate_limited()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False | P2: True → ValidationError(rate_limit, code='rate_limit') | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-123-BB-01` | Phân hoạch | data: P1; rate_limited: P1 | _is_rate_limited()=False | data={'login_email': 'a@b.c', 'login_password': 'pw'} | Gọi _clean_login(data), trả về kết quả từ _clean_login, is_registration vẫn False | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-02` | Phân hoạch | data: P2; rate_limited: P1 | _is_rate_limited()=False | data={'register_email': 'a@b.c', 'register_password': 'pw', 'register_name': 'Alice'} | Gán is_registration = True, gọi _clean_register(data) và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-03` | Phân hoạch | data: P3; rate_limited: P1 | _is_rate_limited()=False | data có đủ cả trường login và register | Ưu tiên gọi _clean_login(data), không gọi _clean_register, is_registration vẫn False | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-04` | Phân hoạch | data: P4; rate_limited: P1 | _is_rate_limited()=False | data={'login_email': 'a@b.c', 'register_email': 'a@b.c'} (thiếu password và name) | Ném ValidationError chứa FIELDS_ERROR | Đúng như kết quả mong đợi | **Pass** |
| `V2-123-BB-05` | Phân hoạch | data: P1; rate_limited: P2 | _is_rate_limited()=True | data={'login_email': 'a@b.c', 'login_password': 'pw'} | Ném ValidationError với code='rate_limit' | Đúng như kết quả mong đợi | **Pass** |
