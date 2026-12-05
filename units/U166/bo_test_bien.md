# U166 · `ReviewAssignmentForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 36–70)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U166_ReviewAssignmentForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U166-BB-05 | Biên | reviewers: 0 phần tử (P2) | event có 2 reviewer | ReviewAssignmentForm(event=demo, reviewers=User.objects.none()) | form.reviewers rỗng (không fallback về event.reviewers vì không phải None) | Đúng như kết quả mong đợi | Pass |
| U166-BB-06 | Cận biên | reviewers: 1 phần tử | event có 2 reviewer u1,u2 | ReviewAssignmentForm(event=demo, reviewers=User.objects.filter(pk=u1.pk)) | list(form.reviewers)==[u1] | Đúng như kết quả mong đợi | Pass |
| U166-BB-07 | Cận biên | số team: 2 trùng track | team A {u1} limit Track1; team B {u2} limit Track1 | ReviewAssignmentForm(event=demo) | reviewers_by_track[Track1]=={u1,u2} (hợp tập) | Đúng như kết quả mong đợi | Pass |
