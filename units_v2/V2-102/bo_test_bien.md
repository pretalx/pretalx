# V2-102 · `FormFlowStep.get_form` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 157–178)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_102_FormFlowStep_get_form.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-102-BVA-01 | Biên | `len(stored_files) = 0` | `request.method='POST'`, `request.FILES={}`, `stored_files={}` | `get_form(from_storage=False)` | Vòng lặp 0 lần; `form_class` nhận `files={}` | Đúng như kết quả mong đợi | Pass |
| V2-102-BVA-02 | Cận biên | `len(stored_files) = 1` | `request.method='POST'`, `request.FILES={}`, `stored_files={'f1': file1}`, `_is_cleared=False` | `get_form(from_storage=False)` | Vòng lặp 1 lần; `form_class` nhận `files={'f1': file1}` | Đúng như kết quả mong đợi | Pass |
| V2-102-BVA-03 | Cận biên | `len(stored_files) = 2` | `request.method='POST'`, `request.FILES={}`, `stored_files={'f1': file1, 'f2': file2}`, `_is_cleared=False` | `get_form(from_storage=False)` | Vòng lặp 2 lần; `form_class` nhận `files={'f1': file1, 'f2': file2}` | Đúng như kết quả mong đợi | Pass |
