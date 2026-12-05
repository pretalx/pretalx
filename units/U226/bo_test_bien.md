# U226 · `TiebreakerOrderingFilter.get_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/filters/ordering.py` (dòng 11–18)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U226_TiebreakerOrderingFilter_get_ordering.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U226-BB-05 | Biên | ordering: P1 / số phần tử=0 | view.ordering=None; request GET không có ?ordering | queryset=Submission.objects.all() | Trả về ['pk'] | Đúng như kết quả mong đợi | Pass |
| U226-BB-06 | Cận biên | ordering: P2 / số phần tử=1 | ordering_fields chứa 'title' | ?ordering=title | Trả về ['title', 'pk'] | Đúng như kết quả mong đợi | Pass |
