# U338 · `BooleanFilter.get_pills` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 403–404)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U338_BooleanFilter_get_pills.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value | P1: True; P2: False | P3: None (không đặt) | không có biên số – chỉ phân hoạch |
| yes_label/no_label | P1: mặc định; P2: tuỳ chỉnh | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U338-BB-01 | value: P1; yes_label/no_label: P2 | BooleanFilter(name='featured', label='Featured', yes_label='Có') | True | label='Featured: Có' | Đúng như kết quả mong đợi | Pass |
| U338-BB-02 | value: P2; yes_label/no_label: P1 | như trên | False | [FilterPill(value='false', label='Featured: No')] | Đúng như kết quả mong đợi | Pass |
| U338-BB-03 | value: P3 | như trên | None | kỳ vọng [] ; thực tế pill 'Featured: No' [NGHI LỖI: None bị coi là False] | XFAIL (NGHI LỖI: None bị coi là False) | XFAIL |
