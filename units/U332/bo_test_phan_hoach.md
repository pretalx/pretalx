# U332 · `ColourColumn.value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 145–148)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U332_ColourColumn_value.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: đối tượng có thuộc tính color (Track); P2: chuỗi/giá trị thường; P3: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U332-BB-01 | value: P1 | Track(name='Web', color='#f00') | value=track | 'Web' (str(track)) | Đúng như kết quả mong đợi | Pass |
| U332-BB-02 | value: P2 | - | value='#00ff00' | '#00ff00' | Đúng như kết quả mong đợi | Pass |
| U332-BB-03 | value: P3 | - | value=None | None | Đúng như kết quả mong đợi | Pass |
