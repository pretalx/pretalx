# U297 · `SubmissionSpeakersReorder.post` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 421–431)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U297_SubmissionSpeakersReorder_post.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U297-BB-05 | Biên | POST['order']: O2 / số id = 0 (min-1) | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST order='' | HttpResponse 400; vị trí không đổi | Đúng như kết quả mong đợi | Pass |
| U297-BB-06 | Biên | POST['order']: O1 / số id = n (biên trên = số role) | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST order='r2,r1' | 204; r2.position=0, r1.position=1; log 'pretalx.submission.speakers.reorder' với old '- A\n- B', new '- B\n- A' | Đúng như kết quả mong đợi | Pass |
| U297-BB-07 | Cận biên | POST['order']: O1 / số id = 1 (n-1) | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST order='r2' | 204; r2.position=0; r1 giữ position 0 (trùng vị trí) [NGHI LỖI: danh sách thiếu role vẫn được chấp nhận, gây position trùng] | Đúng như kết quả mong đợi | Pass |
| U297-BB-08 | Cận biên | POST['order']: O3 / số id = n+1 | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST order='r1,r2,99999' | 400 (ValueError 'Unknown speaker role'); transaction atomic → không đổi position | Đúng như kết quả mong đợi | Pass |
