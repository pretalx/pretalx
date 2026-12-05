# V2-308 · `ReviewerForProposalForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 82–96)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_308_ReviewerForProposalForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-308-BB-04 | Biên | `len(self.submissions) = 0` (0 lần lặp) | `submissions=[]` | `ReviewerForProposalForm.__init__(form)` | `len(form.fields) == 0` | Đúng như kết quả mong đợi | Pass |
| V2-308-BB-05 | Cận biên | `len(self.submissions) = 1` (1 lần lặp) | `submissions=[S1]` | `ReviewerForProposalForm.__init__(form)` | `list(form.fields.keys()) == ["SUB1"]` | Đúng như kết quả mong đợi | Pass |
| V2-308-BB-06 | Cận biên | `len(self.submissions) = 2` (2 lần lặp) | `submissions=[S1, S2]` | `ReviewerForProposalForm.__init__(form)` | `list(form.fields.keys()) == ["SUB1", "SUB2"]` | Đúng như kết quả mong đợi | Pass |
