# U229 · `JsonSubfieldMixin._apply_json_subfields` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 58–67)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U229_JsonSubfieldMixin__apply_json_subfields.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cleaned_data chứa field? | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| getattr(instance, path) | P1: dict sẵn; P2: None/không có thuộc tính | - | không có biên số – chỉ phân hoạch |
| Meta.json_fields | P1: nhiều field cùng path; P2: các path khác nhau; P3: rỗng | - | số field: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U229-BB-01 | cleaned_data chứa field?: P1; getattr(instance, path): P1; Meta.json_fields: P2 | json_fields={'a':'flags','c':'opts'}; instance.flags={'b':1}; instance.opts={'z':0} | cleaned_data={'a':True,'c':2} | instance.flags={'b':1,'a':True}; instance.opts={'z':0,'c':2}; trả {'flags','opts'} | Đúng như kết quả mong đợi | Pass |
| U229-BB-02 | cleaned_data chứa field?: P2 | như trên | cleaned_data={} | instance.flags giữ nguyên; trả set() | Đúng như kết quả mong đợi | Pass |
| U229-BB-03 | getattr(instance, path): P2; Meta.json_fields: P1 | json_fields={'a':'flags','b':'flags'}; instance.flags=None | cleaned_data={'a':5,'b':6} | instance.flags={'a':5,'b':6}; trả {'flags'} | Đúng như kết quả mong đợi | Pass |
