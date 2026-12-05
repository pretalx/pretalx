# V2-118 · `LanguageWidgetMixin.optgroups` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 68–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_118_LanguageWidgetMixin_optgroups.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-118-BB-06 | Biên | số phần tử `self.choices`: 0 (min) | `LANGUAGES_INFORMATION` hợp lệ | `choices=[]`, `value=[]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-07 | Cận biên | số phần tử `self.choices`: 1 (min+1) | `en` official | `choices=[("en", "English")]`, `value=[]` | 1 nhóm chứa 1 option tại `index=0` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-08 | Cận biên | số phần tử `self.choices`: 2 (vòng lặp 2 lần) | `en`, `de` đều official | `choices=[("en", "English"), ("de", "German")]`, `value=["en", "de"]` | 1 nhóm official chứa 2 option (`index=0, 1`), cả hai `selected=True` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-09 | Biên | số phần tử `value`: 0 (min) | `en`, `vi` hợp lệ | `choices=[("en", "English"), ("vi", "Vietnamese")]`, `value=[]` | Không có option nào `selected=True` | Đúng như kết quả mong đợi | Pass |
| V2-118-BB-10 | Cận biên | số phần tử `value`: 1 (min+1) | `en`, `vi` hợp lệ | `choices=[("en", "English"), ("vi", "Vietnamese")]`, `value=["en"]` | Chỉ option `"en"` có `selected=True`, `"vi"` có `selected=False` | Đúng như kết quả mong đợi | Pass |
