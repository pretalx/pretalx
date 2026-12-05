# U204 · `I18nLabelMixin.id_for_label` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 230–241)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U204_I18nLabelMixin_id_for_label.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| id_ | P1: chuỗi không rỗng | P2: '' / None | không có biên số – chỉ phân hoạch |
| vị trí locale đầu tiên được bật (first) | P1: tồn tại | P2: không có locale nào trong enabled_locales | first: 0 (min), 1, len-1 (max) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U204-BB-01 | id_: P1; vị trí locale đầu tiên được bật: P1 | locales=['en','de'], enabled_locales=['de'] | id_='id_title' | 'id_title_1' | Đúng như kết quả mong đợi | Pass |
| U204-BB-02 | id_: P2 | locales=['en','de'], enabled_locales=['en'] | id_='' | '' | Đúng như kết quả mong đợi | Pass |
| U204-BB-03 | vị trí locale đầu tiên được bật: P2 | locales=['en'], enabled=['de'] | id_='id_name' | '' | Đúng như kết quả mong đợi | Pass |
