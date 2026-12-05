# U143 · `CfPEditorMixin._get_ordered_field_keys` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 961–973)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U143_CfPEditorMixin__get_ordered_field_keys.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U143-BB-05 | Biên | fields_config: 0 phần tử | - | _get_ordered_field_keys([], ['a','b']) | ['a','b'] | Đúng như kết quả mong đợi | Pass |
| U143-BB-06 | Cận biên | fields_config: 1 phần tử | - | _get_ordered_field_keys([{'key':'a'}], ['a','b']) | ['a','b'] | Đúng như kết quả mong đợi | Pass |
| U143-BB-07 | Cận biên | thiếu 2 key bắt buộc | - | _get_ordered_field_keys([{'key':'c'}], ['x','y','c'], always_required={'x','y'}) | Mong đợi ['x','y','c'] (giữ thứ tự step); thực tế ['y','x','c'] do insert(0) lần lượt [NGHI LỖI: thứ tự các field bắt buộc bị đảo] | XFAIL (NGHI LỖI: thứ tự field bắt buộc bị đảo do insert(0)) | XFAIL |
