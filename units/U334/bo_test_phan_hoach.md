# U334 · `TableSerializer.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 47–49)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U334_TableSerializer___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| options | P1: None; P2: dict ghi đè key mặc định; P3: dict có key mới | - | không có biên số – chỉ phân hoạch |
| event.locales | P1: 1 locale; P2: >=2 locale | - | 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U334-BB-01 | options: P1; event.locales: P1 | CSVSerializer, event 1 locale | options=None | self.options={'delimiter':',','list_delimiter':'newline'}; self.event is event | Đúng như kết quả mong đợi | Pass |
| U334-BB-02 | options: P2; event.locales: P2 | CSVSerializer, event.locales=['en','de'], event.locale='en' | options={'delimiter':';'} | self.options={'locale':'en','delimiter':';','list_delimiter':'newline'} | Đúng như kết quả mong đợi | Pass |
| U334-BB-03 | options: P3 | như trên | options={'foo':1} | options chứa thêm 'foo':1 | Đúng như kết quả mong đợi | Pass |
