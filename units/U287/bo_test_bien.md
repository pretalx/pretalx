# U287 · `TestMailView.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 69–106)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U287_TestMailView_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U287-BB-06 | Biên | ADMINS: 1 | ADMINS=['a@x.org']; task mock thành công | POST | task_send_transient.apply gọi với to=['a@x.org']; messages.success 'Test email sent successfully to: a@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | Pass |
| U287-BB-07 | Cận biên | ADMINS: 2 | ADMINS=['a@x.org','b@x.org']; task thành công | POST | messages.success '... to: a@x.org, b@x.org' | Đúng như kết quả mong đợi | Pass |
