# V2-365 · `UserForm.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 421–432)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_365_UserForm_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.cleaned_data``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.cleaned_data` | P1: có `"user_id"` truthy (đăng nhập sẵn) → trả về `user_id`; P2: không có / falsy `"user_id"` và đủ `"register_email"`, `"register_name"`, `"register_password"` → tạo user mới qua `create_user` và lưu `"user_id"` | P3: không có `"user_id"` và thiếu khóa đăng ký bắt buộc (`register_email` / `register_name` / `register_password`) → `KeyError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-365-BB-01 | self.cleaned_data: P1 | `create_user` được stub theo dõi số lần gọi | `self.cleaned_data = {"user_id": 42}` | Trả về `42`; không gọi `create_user` | Đúng như kết quả mong đợi | Pass |
| V2-365-BB-02 | self.cleaned_data: P2 (không có `user_id`) | `create_user` được stub trả về user giả có `pk=99` | `self.cleaned_data = {"register_email": "a@example.com", "register_name": "Alice", "register_password": "secret"}` | Gọi `create_user(email="a@example.com", name="Alice", password="secret")`; gán `cleaned_data["user_id"] = 99`; trả về `99` | Đúng như kết quả mong đợi | Pass |
| V2-365-BB-03 | self.cleaned_data: P2 (`user_id=None`) | `create_user` được stub trả về user giả có `pk=7` | `self.cleaned_data = {"user_id": None, "register_email": "b@example.com", "register_name": "Bob", "register_password": "pw"}` | Gọi `create_user(...)`; cập nhật `cleaned_data["user_id"] = 7`; trả về `7` | Đúng như kết quả mong đợi | Pass |
| V2-365-BB-04 | self.cleaned_data: P3 | Không có `user_id` | `self.cleaned_data = {"register_email": "c@example.com"}` | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
