# V2-377 · `cfp_deadlines` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/cfp.py` (dòng 21–29)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_377_cfp_deadlines.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-377-BB-05 | Biên | `len(submission_types_by_deadline(event)) = 0` (biên dưới) | `cfp.deadline=None`, `tz=UTC` | `submission_types_by_deadline` trả `{}` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-377-BB-06 | Cận biên | `len(submission_types_by_deadline(event)) = 1`, `len(types) = 1` (min + 1) | `cfp.deadline=None`, `tz=UTC` | `submission_types_by_deadline` trả `{dt1: [st1]}` | `[(dt1, st1)]` | Đúng như kết quả mong đợi | Pass |
| V2-377-BB-07 | Cận biên | `len(submission_types_by_deadline(event)) = 2`, mỗi mốc có 1 loại (min + 2) | `cfp.deadline=None`, `tz=UTC` | `submission_types_by_deadline` trả `{dt1: [st1], dt2: [st2]}` | `[(dt1, st1), (dt2, st2)]` | Đúng như kết quả mong đợi | Pass |
