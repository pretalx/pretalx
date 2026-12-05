# U138 · `PretalxTable.as_values` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 249–258)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U138_PretalxTable_as_values.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `số dòng`, `exclude_columns`, `Input [self, exclude_columns] → record.code`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`số dòng`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| exclude_columns | P1: None; P2: tập tên cột | - | không có biên số – chỉ phân hoạch |
| Input [self, exclude_columns] → record.code | P1: có; P2: None/'' -> dùng pk | - | không có biên số – chỉ phân hoạch |
| số dòng | P1: 0; P2: >=1 | - | 0, 1, nom=3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U138-BB-01 | exclude_columns: P1; record.code: P1; số dòng: P2 | 3 submission có code 'A1','A2','A3'; export_columns [title, state] | list(table.as_values()) | 4 phần tử: header ['ID','Title','State'] + 3 dòng theo thứ tự rows, cột đầu là code | Đúng như kết quả mong đợi | Pass |
| U138-BB-02 | exclude_columns: P2; record.code: P2 | 1 record không có code, pk=9, title='T'; export_columns [title, state] | list(table.as_values(exclude_columns=['state'])) | [['ID','Title'], [9, 'T']] | Đúng như kết quả mong đợi | Pass |
