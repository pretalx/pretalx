# V2-123 · `UserForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 399–419)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_123_UserForm_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data` (`super().clean()`)`, ``self._is_rate_limited()``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data` (`super().clean()`) | P1: đủ `login_email` & `login_password`; P2: đủ `register_email`, `register_password`, `register_name`; P3: đủ cả đăng nhập lẫn đăng ký (ưu tiên đăng nhập) | P4: thiếu cả đăng nhập lẫn đăng ký (rỗng hoặc điền dở dang) → `ValidationError(FIELDS_ERROR)` | không có biên số – chỉ phân hoạch |
| `self._is_rate_limited()` | P1: `False` | P2: `True` → `ValidationError(rate_limit, code="rate_limit")` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-123-BB-01 | data: P1; rate_limited: P1 | `_is_rate_limited()=False` | `data={"login_email": "a@b.c", "login_password": "pw"}` | Gọi `_clean_login(data)`, trả về kết quả từ `_clean_login`, `is_registration` vẫn `False` | Đúng như kết quả mong đợi | Pass |
| V2-123-BB-02 | data: P2; rate_limited: P1 | `_is_rate_limited()=False` | `data={"register_email": "a@b.c", "register_password": "pw", "register_name": "Alice"}` | Gán `is_registration = True`, gọi `_clean_register(data)` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
| V2-123-BB-03 | data: P3; rate_limited: P1 | `_is_rate_limited()=False` | `data` có đủ cả trường login và register | Ưu tiên gọi `_clean_login(data)`, không gọi `_clean_register`, `is_registration` vẫn `False` | Đúng như kết quả mong đợi | Pass |
| V2-123-BB-04 | data: P4; rate_limited: P1 | `_is_rate_limited()=False` | `data={"login_email": "a@b.c", "register_email": "a@b.c"}` (thiếu password và name) | Ném `ValidationError` chứa `FIELDS_ERROR` | Đúng như kết quả mong đợi | Pass |
| V2-123-BB-05 | data: P1; rate_limited: P2 | `_is_rate_limited()=True` | `data={"login_email": "a@b.c", "login_password": "pw"}` | Ném `ValidationError` với `code="rate_limit"` | Đúng như kết quả mong đợi | Pass |
