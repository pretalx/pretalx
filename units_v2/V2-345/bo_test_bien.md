# U290 · `TeamMemberDelete.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 289–304)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U290_TeamMemberDelete_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U290-BB-05 | Biên | warnings: 1 | check_access_permissions trả [('code','w1')] | POST xóa m | 1 messages.warning 'w1'; success; redirect | Đúng như kết quả mong đợi | Pass |
| U290-BB-06 | Cận biên | warnings: 2 | trả [('c1','w1'),('c2','w2')] | POST xóa m | 2 messages.warning 'w1','w2' theo thứ tự | Đúng như kết quả mong đợi | Pass |
