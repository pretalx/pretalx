# U055 · `ReviewDashboard.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/review.py` (dòng 143–212)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U055_ReviewDashboard_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U055-BB-09 | Biên | số mục hợp lệ: n_ok=0; n_error=0 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản) | POST rỗng | message error '... all 0 proposals.'; 200 [NGHI LỖI: như trên] | Đúng như kết quả mong đợi | Pass |
| U055-BB-10 | Cận biên | n_ok=1; n_error=1 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản) | POST s-ABC=accept, s-NOPE=accept | ABC ACCEPTED; message success 'Success! 1 proposals were accepted, 0 proposals were rejected. We were unable to change the state of 1 proposals.' | Đúng như kết quả mong đợi | Pass |
| U055-BB-11 | Cận biên | n_ok=2; n_error=1 | event E, user orga U có quyền accept/reject; submission ABC (SUBMITTED, speaker có tài khoản); thêm submission GHI SUBMITTED | POST s-ABC=accept, s-GHI=reject, s-NOPE=accept | ABC ACCEPTED, GHI REJECTED; message success 'Success! 1 proposals were accepted, 1 proposals were rejected. We were unable to change the state of 1 proposals.' | Đúng như kết quả mong đợi | Pass |
