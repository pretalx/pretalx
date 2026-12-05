# U143 · `CfPEditorMixin._get_ordered_field_keys` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 961–973)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U143_CfPEditorMixin__get_ordered_field_keys.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| fields_config | P1: list khác rỗng; P2: [] hoặc None -> list(step_fields) | P3: phần tử thiếu 'key' hoặc key rỗng -> bỏ qua | số phần tử: 0, 1, nhiều |
| key thuộc step_fields nhưng không có trong config | P1: thuộc always_required -> chèn đầu; P2: không -> nối cuối | - | số key bắt buộc bị thiếu: 0, 1, 2 |
| always_required | P1: set; P2: None -> set() | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U143-BB-01 | fields_config: P1; key thuộc step_fields nhưng không có trong config: P1; always_required: P1 | - | _get_ordered_field_keys([{'key':'b'}], ['title','b','c'], always_required={'title'}) | ['title','b','c'] | Đúng như kết quả mong đợi | Pass |
| U143-BB-02 | key thuộc step_fields nhưng không có trong config: P2; always_required: P2 | - | _get_ordered_field_keys([{'key':'b'},{'key':'a'}], ['a','b','c'], always_required=None) | ['b','a','c'] | Đúng như kết quả mong đợi | Pass |
| U143-BB-03 | fields_config: P2 | - | _get_ordered_field_keys(None, ('a','b')) | ['a','b'] (kiểu list) | Đúng như kết quả mong đợi | Pass |
| U143-BB-04 | fields_config: P3 | - | _get_ordered_field_keys([{'label':'x'},{'key':''},{'key':'a'}], ['a']) | ['a'] | Đúng như kết quả mong đợi | Pass |
