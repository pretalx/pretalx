# U395 · `_locale_choices` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 406–411)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U395_locale_choices.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.named_content_locales | P1: 1 locale; P2: nhiều locale | - | không có biên số – chỉ phân hoạch |
| số submission theo content_locale | P1: 0; P2: >=1 | - | count=0, 1, nhiều |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U395-BB-01 | named_content_locales: P2; số submission: P2 | locales en,de; 3 submission en, 1 de | bound | [FilterChoice('en','English',count=3), FilterChoice('de','Deutsch',count=1)] | Đúng như kết quả mong đợi | Pass |
| U395-BB-02 | named_content_locales: P1; số submission: P1 | chỉ en; không submission | bound | [FilterChoice('en',...,count=0)] | Đúng như kết quả mong đợi | Pass |
