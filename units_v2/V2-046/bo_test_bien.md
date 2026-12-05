# V2-046 · `InfoStep.get_resource_formset` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 106–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_046_InfoStep_get_resource_formset.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-046-BB-06 | Biên | `stored_files` có 0 phần tử (`{}`) | POST, `FILES={"a": "v1"}`, `_get_stored_resource_files() == {}` | `submission=None, from_storage=False` | Formset với `files={"a": "v1"}` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-07 | Cận biên | `stored_files` có 1 phần tử | POST, `FILES={}`, `_get_stored_resource_files() == {"f1": "v1"}` | `submission=None, from_storage=False` | Formset với `files={"f1": "v1"}` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-08 | Cận biên | `stored_files` có 2 phần tử | POST, `FILES={}`, `_get_stored_resource_files() == {"f1": "v1", "f2": "v2"}` | `submission=None, from_storage=False` | Formset với `files={"f1": "v1", "f2": "v2"}` (vòng lặp 2 lần) | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-09 | Biên | `cfp_session["data"]["info__resources"]` có 0 phần tử (`{}`) | GET, `cfp_session={"data": {"info__resources": {}}}` | `submission=None, from_storage=False` | Formset không có `data`/`files` | Đúng như kết quả mong đợi | Pass |
| V2-046-BB-10 | Cận biên | `cfp_session["data"]["info__resources"]` có 1 phần tử | GET, `cfp_session={"data": {"info__resources": {"r": "1"}}}` | `submission=None, from_storage=False` | Formset với `data` chứa `"r": "1"` | Đúng như kết quả mong đợi | Pass |
