# V2-103 · `InfoStep.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 201–216)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_103_InfoStep_get_context_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-103-BVA-01 | Biên | `len(formset.forms) = 0` | `formset` truthy với `forms=[]`, `_resources_enabled=False` | `get_context_data()` | Vòng lặp 0 lần; `result["resource_formset"] is formset` | Đúng như kết quả mong đợi | Pass |
| V2-103-BVA-02 | Cận biên | `len(formset.forms) = 1` | `formset` có 1 form (`prefix="r-0"`), `stored_files={"r-0-resource": file("a.pdf")}` | `get_context_data()` | Vòng lặp 1 lần; `forms[0].fields["resource"].widget.stored_filename == "a.pdf"` | Đúng như kết quả mong đợi | Pass |
| V2-103-BVA-03 | Cận biên | `len(formset.forms) = 2` | `formset` có 2 form (`r-0`, `r-1`), chỉ `r-0` có file `"a.pdf"` | `get_context_data()` | Vòng lặp 2 lần; `forms[0]` có `"a.pdf"`, `forms[1]` có `None` | Đúng như kết quả mong đợi | Pass |
