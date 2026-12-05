# U229 · `JsonSubfieldMixin._apply_json_subfields` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 58–67)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U229_JsonSubfieldMixin__apply_json_subfields.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U229-BB-04 | Biên | Meta.json_fields: P3 – 0 field | json_fields={} | cleaned_data={'a':1} | trả set() | Đúng như kết quả mong đợi | Pass |
| U229-BB-05 | Cận biên | json_fields: 2 cùng path | {'a':'flags','b':'flags'} | cleaned_data={'a':1,'b':2} | flags chứa a=1,b=2; trả {'flags'} | Đúng như kết quả mong đợi | Pass |
