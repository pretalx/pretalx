# U151 · `JsonSubfieldMixin.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 42–56)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U151_JsonSubfieldMixin___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U151-BB-05 | Biên | Meta.json_fields: P2 – 0 cặp | Meta.json_fields={} | Form(instance=event) | không thay đổi initial nào | Đúng như kết quả mong đợi | Pass |
| U151-BB-06 | Cận biên | json_fields: 2 | 2 field cùng path | Form(instance=event) | cả 2 field có initial đúng | Đúng như kết quả mong đợi | Pass |
