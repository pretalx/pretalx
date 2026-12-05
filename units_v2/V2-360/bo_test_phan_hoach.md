# V2-360 · `create_user` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/user.py` (dòng 30–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_360_create_user.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``name``, ``password``, ``**kwargs` (`locale`, `timezone`, khác)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `name` | P1: `None` hoặc `""` hoặc toàn khoảng trắng → `""`; P2: chuỗi có khoảng trắng đầu/cuối → cắt khoảng trắng | không có | không có biên số – chỉ phân hoạch |
| `password` | P1: `None` → gọi `set_unusable_password()`; P2: chuỗi khác `None` → gọi `set_password(password)` | không có | không có biên số – chỉ phân hoạch |
| `**kwargs` (`locale`, `timezone`, khác) | P1: không truyền `locale`/`timezone` → lấy mặc định `get_language()` và `get_current_timezone_name()`; P2: truyền tường minh `locale`, `timezone` và kwargs bổ sung → giữ nguyên và chuyển tiếp cho `User` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-360-BB-01 | `name`: P1 (`None`); `password`: P1 (`None`); `**kwargs`: P1 | `User`, `get_language -> "en"`, `get_current_timezone_name -> "UTC"` được stub | `create_user(email="a@example.com", name=None)` | `User` nhận `email="a@example.com", name="", locale="en", timezone="UTC"`; gọi `set_unusable_password()`, `clean()`, `save()`; không gọi `set_password`; trả về `user` | Đúng như kết quả mong đợi | Pass |
| V2-360-BB-02 | `name`: P2 (`"  Alice  "`); `password`: P2 (`"secret"`); `**kwargs`: P2 | `User` được stub | `create_user(email="b@example.com", name="  Alice  ", password="secret", locale="de", timezone="Europe/Berlin", is_active=False)` | `User` nhận `name="Alice"`, `locale="de"`, `timezone="Europe/Berlin"`, `is_active=False`; gọi `set_password("secret")`, `clean()`, `save()`; không gọi `set_unusable_password` | Đúng như kết quả mong đợi | Pass |
| V2-360-BB-03 | `name`: P1 (`"   "`); `password`: P2 (`""`); `**kwargs`: P1 | `User` được stub | `create_user(email="c@example.com", name="   ", password="")` | `User` nhận `name=""`; gọi `set_password("")` (vì `"" is not None`), `clean()`, `save()` | Đúng như kết quả mong đợi | Pass |
