# U283 · `can_change_any_organiser_settings` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/rules.py` (dòng 67–70)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U283_can_change_any_organiser_settings.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U283-BB-04 | Biên | teams: 0 | admin=False; không team | user, obj | False | Đúng như kết quả mong đợi | Pass |
| U283-BB-05 | Cận biên | teams có quyền: 1 | admin=False; đúng 1 team B(can_change_organiser_settings=True) | user, obj | True | Đúng như kết quả mong đợi | Pass |
