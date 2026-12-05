# U207 · `filters_to_querydict` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 366–373)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U207_filters_to_querydict.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `filters`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`filters`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| filters | P1: None; P2: {} ; P3: dict giá trị scalar; P4: dict giá trị list/tuple | - | số phần tử list: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U207-BB-01 | filters: P1 | - | None | QueryDict rỗng, mutable (_mutable=True) | Đúng như kết quả mong đợi | Pass |
| U207-BB-02 | filters: P2 | - | {} | QueryDict rỗng | Đúng như kết quả mong đợi | Pass |
| U207-BB-03 | filters: P3 | - | {'q':'x','n':5} | q='x', n='5' | Đúng như kết quả mong đợi | Pass |
| U207-BB-04 | filters: P4 | - | {'state':['a','b']} | getlist('state')=['a','b'] | Đúng như kết quả mong đợi | Pass |
