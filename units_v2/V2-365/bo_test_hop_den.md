# Bộ kiểm thử Hộp đen hợp nhất — V2-365 (`UserForm.save`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_365_UserForm_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.cleaned_data`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.cleaned_data` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có "user_id" truthy (đăng nhập sẵn) → trả về user_id; P2: không có / falsy "user_id" và đủ "register_email", "register_name", "register_password" → tạo user mới qua create_user và lưu "user_id" | P3: không có "user_id" và thiếu khóa đăng ký bắt buộc (register_email / register_name / register_password) → KeyError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-365-BB-01` | Phân hoạch | self.cleaned_data: P1 | create_user được stub theo dõi số lần gọi | self.cleaned_data = {"user_id": 42} | Trả về 42; không gọi create_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-365-BB-02` | Phân hoạch | self.cleaned_data: P2 (không có user_id) | create_user được stub trả về user giả có pk=99 | self.cleaned_data = {"register_email": "a@example.com", "register_name": "Alice", "register_password": "secret"} | Gọi create_user(email="a@example.com", name="Alice", password="secret"); gán cleaned_data["user_id"] = 99; trả về 99 | Đúng như kết quả mong đợi | **Pass** |
| `V2-365-BB-03` | Phân hoạch | self.cleaned_data: P2 (user_id=None) | create_user được stub trả về user giả có pk=7 | self.cleaned_data = {"user_id": None, "register_email": "b@example.com", "register_name": "Bob", "register_password": "pw"} | Gọi create_user(...); cập nhật cleaned_data["user_id"] = 7; trả về 7 | Đúng như kết quả mong đợi | **Pass** |
| `V2-365-BB-04` | Phân hoạch | self.cleaned_data: P3 | Không có user_id | self.cleaned_data = {"register_email": "c@example.com"} | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
