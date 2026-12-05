# U218 · `SubmissionContent._formset` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 576–596)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U218_SubmissionContent__formset.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U218-BB-04 | Biên | số resource=0 (min) | user orga; event E; submission ABC; request_resources=True; ABC không có resource | GET | Formset với 0 form | Đúng như kết quả mong đợi | Pass |
| U218-BB-05 | Cận biên | số resource=1 (min+1) | user orga; event E; submission ABC; ABC có 1 resource | GET | Formset với 1 form | Đúng như kết quả mong đợi | Pass |
| U218-BB-06 | Cận biên | số resource=2 (min+2) | user orga; event E; submission ABC; request_resources=True; ABC có 2 resource | GET | Formset unbound (is_bound=False), prefix 'resource', 2 form (extra=0), can_delete=True | Đúng như kết quả mong đợi | Pass |
