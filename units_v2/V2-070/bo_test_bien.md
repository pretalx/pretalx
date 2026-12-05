# V2-070 · `PretalxSerializer.get_extra_flex_field` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 139–155)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_070_PretalxSerializer_get_extra_flex_field.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-070-BB-05 | Biên | len(expand[0]) == 0 (danh sách expand rỗng) | extra_flex_field_config={'expand': ([], {})} | extra_field='answers' | Trả về None | Đúng như kết quả mong đợi | Pass |
| V2-070-BB-06 | Cận biên | len(expand[0]) == 1 và len(extra_flex_field_config) == 1 (vòng lặp 1 lần) | extra_flex_field_config={'expand': (['answers'], {})} | extra_field='answers' | Khởi tạo và trả về serializer | Đúng như kết quả mong đợi | Pass |
| V2-070-BB-07 | Cận biên | len(extra_flex_field_config) == 2 (vòng lặp 2 lần, có khóa nested) | extra_flex_field_config={'expand': (['answers'], {}), 'fields': ([], {'answers': ['id']})} | extra_field='answers' | Khởi tạo serializer kèm fields=['id'] | Đúng như kết quả mong đợi | Pass |
