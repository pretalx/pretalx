# V2-138 · `BaseCfPStep.get_prev_applicable` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 65–70)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_138_BaseCfPStep_get_prev_applicable.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-138-BB-05 | Biên | Độ sâu chuỗi `_previous` = 0 (`_previous = None`) | `step._previous = None` | `step.get_prev_applicable(request)` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-138-BB-06 | Cận biên | Độ sâu chuỗi `_previous` = 1 (1 bước trước, khả dụng) | `step._previous = s1`, `s1.is_applicable=True`, `s1._previous = None` | `step.get_prev_applicable(request)` | Trả về `s1` | Đúng như kết quả mong đợi | Pass |
| V2-138-BB-07 | Cận biên | Độ sâu chuỗi `_previous` = 2 (bước 1 không khả dụng, bước 2 khả dụng) | `step._previous = s1` (`False`), `s1._previous = s2` (`True`) | `step.get_prev_applicable(request)` | Trả về `s2` | Đúng như kết quả mong đợi | Pass |
