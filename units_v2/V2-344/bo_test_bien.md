# V2-344 · `TeamView.perform_delete` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 172–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_344_TeamView_perform_delete.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-344-BB-03 | Biên | `len(warnings) = 0` (vòng lặp 0 lần) | `check_access_permissions` trả về `[]` | `view.perform_delete()` | Không gọi `messages.warning`; gọi `messages.success`; trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-344-BB-04 | Cận biên | `len(warnings) = 1` (vòng lặp 1 lần) | `check_access_permissions` trả về `[("k1", "Only warning")]` | `view.perform_delete()` | Gọi `messages.warning` đúng 1 lần với `"Only warning"`; trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-344-BB-05 | Cận biên | `len(warnings) = 2` (vòng lặp 2 lần) | `check_access_permissions` trả về `[("k1", "W1"), ("k2", "W2")]` | `view.perform_delete()` | Gọi `messages.warning` đúng 2 lần với `"W1"`, `"W2"`; trả về `True` | Đúng như kết quả mong đợi | Pass |
