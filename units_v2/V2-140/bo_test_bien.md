# V2-140 · `InfoStep.is_valid` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 163–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_140_InfoStep_is_valid.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-140-BB-07 | Biên | `len(request.POST) = 0` (min, vòng lặp lọc 0 phần tử) | `_resources_enabled=True`, `POST={}`, `form_valid=True`, `formset_valid=True`, `required=False` | `step.is_valid()` | Trả về `True`; `cfp_session["data"]["info__resources"] == {}` | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-08 | Cận biên | `len(request.POST) = 1` (min+1, 1 khóa `"resource-0-desc"`) | `_resources_enabled=True`, `POST={"resource-0-desc": "slides"}`, `required=False` | `step.is_valid()` | Trả về `True`; `info__resources == {"resource-0-desc": "slides"}` | Đúng như kết quả mong đợi | Pass |
| V2-140-BB-09 | Cận biên | `len(request.POST) = 2` (min+2, 1 khóa `"resource-"` + 1 khóa khác) | `_resources_enabled=True`, `POST={"resource-0-desc": "slides", "other": "ignore"}`, `required=False` | `step.is_valid()` | Trả về `True`; `info__resources == {"resource-0-desc": "slides"}` | Đúng như kết quả mong đợi | Pass |
