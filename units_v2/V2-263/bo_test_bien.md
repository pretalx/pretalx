# V2-263 · `ObjectTypeFilter.get_choices` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/log.py` (dòng 22–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_263_ObjectTypeFilter_get_choices.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-263-BB-04 | Biên | số `ContentType` = 0 (biên dưới) | `self.event = ev`, ORM trả rỗng `[]` | `ObjectTypeFilter.get_choices(fake)` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-263-BB-05 | Cận biên | số `ContentType` = 1 (cận biên dưới) | `self.event = ev`, ORM trả `[ct(id=10, label="Room")]` | `ObjectTypeFilter.get_choices(fake)` | `[FilterChoice(value="10", label="Room")]` | Đúng như kết quả mong đợi | Pass |
| V2-263-BB-06 | Cận biên | số `ContentType` = 2 (ngược thứ tự nhãn) | `self.event = ev`, ORM trả `[ct(id=5, label="Zeta"), ct(id=3, label="Alpha")]` | `ObjectTypeFilter.get_choices(fake)` | `[FilterChoice(value="3", label="Alpha"), FilterChoice(value="5", label="Zeta")]` | Đúng như kết quả mong đợi | Pass |
