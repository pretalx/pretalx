# Bộ kiểm thử Hộp đen hợp nhất — V2-360 (`create_user`)

- **File nguồn:** `src/pretalx/person/domain/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_360_create_user.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `name`, `password`, `**kwargs (locale, timezone, khác)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `name` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: None hoặc "" hoặc toàn khoảng trắng → ""; P2: chuỗi có khoảng trắng đầu/cuối → cắt khoảng trắng | không có | không có biên số – chỉ phân hoạch |
| `password` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None → gọi set_unusable_password(); P2: chuỗi khác None → gọi set_password(password) | không có | không có biên số – chỉ phân hoạch |
| `**kwargs (locale, timezone, khác)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không truyền locale/timezone → lấy mặc định get_language() và get_current_timezone_name(); P2: truyền tường minh locale, timezone và kwargs bổ sung → giữ nguyên và chuyển tiếp cho User | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-360-BB-01` | Phân hoạch | name: P1 (None); password: P1 (None); **kwargs: P1 | User, get_language -> "en", get_current_timezone_name -> "UTC" được stub | create_user(email="a@example.com", name=None) | User nhận email="a@example.com", name="", locale="en", timezone="UTC"; gọi set_unusable_password(), clean(), save(); không gọi set_password; trả về user | Đúng như kết quả mong đợi | **Pass** |
| `V2-360-BB-02` | Phân hoạch | name: P2 ("  Alice  "); password: P2 ("secret"); **kwargs: P2 | User được stub | create_user(email="b@example.com", name="  Alice  ", password="secret", locale="de", timezone="Europe/Berlin", is_active=False) | User nhận name="Alice", locale="de", timezone="Europe/Berlin", is_active=False; gọi set_password("secret"), clean(), save(); không gọi set_unusable_password | Đúng như kết quả mong đợi | **Pass** |
| `V2-360-BB-03` | Phân hoạch | name: P1 ("   "); password: P2 (""); **kwargs: P1 | User được stub | create_user(email="c@example.com", name="   ", password="") | User nhận name=""; gọi set_password("") (vì "" is not None), clean(), save() | Đúng như kết quả mong đợi | **Pass** |
