# U006 · `ReviewTable.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 606–709)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U006_ReviewTable___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U006-BB-08 | Biên | independent_categories: 0 | event demo | ReviewTable(data=qs, event=demo, user=orga, independent_categories=[]) | Không có cột 'independent_score_*' | Đúng như kết quả mong đợi | Pass |
| U006-BB-09 | Biên | SUBMITTED: 0 | user có quyền accept_or_reject; event không có submission state SUBMITTED | ReviewTable(data=qs, event=demo, user=orga, can_accept_submissions=None) | can_accept_submissions False; không có cột 'actions' | Đúng như kết quả mong đợi | Pass |
| U006-BB-10 | Cận biên | independent_categories: 2 | c1, c2 độc lập | ReviewTable(data=qs, event=demo, user=orga, independent_categories=[c1,c2]) | 2 cột 'independent_score_<c1.pk>', 'independent_score_<c2.pk>' theo thứ tự | Đúng như kết quả mong đợi | Pass |
| U006-BB-11 | Cận biên | SUBMITTED: 1 | user có quyền accept_or_reject; event có 1 submission SUBMITTED | ReviewTable(data=qs, event=demo, user=orga, can_accept_submissions=None) | can_accept_submissions True; có cột 'actions' | Đúng như kết quả mong đợi | Pass |
