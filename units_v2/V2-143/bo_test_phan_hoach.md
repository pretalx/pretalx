# U266 · `check_admin_email` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/checks.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U266_check_admin_email.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `settings.ADMINS (số phần tử)`, `app_configs`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`settings.ADMINS (số phần tử)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| app_configs | P1: None hoặc [] (falsy) → kiểm tra cấu hình | P2: danh sách app config khác rỗng → bỏ qua, trả [] | không có biên số – chỉ phân hoạch |
| settings.ADMINS (số phần tử) | P1: len=0 → cảnh báo I002; P2: len>=1 → [] | - | 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U266-BB-01 | app_configs: P2 | settings.ADMINS=[] | app_configs=[<AppConfig common>] | Trả về [] (không kiểm tra ADMINS) | Đúng như kết quả mong đợi | Pass |
