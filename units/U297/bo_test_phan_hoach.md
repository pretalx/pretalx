# U297 · `SubmissionSpeakersReorder.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 421–431)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U297_SubmissionSpeakersReorder_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| POST['order'] | O1: danh sách id role hợp lệ phân tách bởi ',' | O2: thiếu/''; O3: chứa id không thuộc submission; O4: ',' (phần tử rỗng) | số id: 0, 1, n (=số role), n+1 |
| thứ tự mới so với cũ | D1: khác → ghi log; D2: giống → không log | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U297-BB-01 | POST['order']: O1; thứ tự: D1 | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST order='r2,r1' | 204; r2.position=0, r1.position=1; log 'pretalx.submission.speakers.reorder' với old '- A\n- B', new '- B\n- A' | Đúng như kết quả mong đợi | Pass |
| U297-BB-02 | POST['order']: O1; thứ tự: D2 | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST order='r1,r2' | 204; không tạo log (thứ tự không đổi) | Đúng như kết quả mong đợi | Pass |
| U297-BB-03 | POST['order']: O2 (thiếu) | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST {} | 400 | Đúng như kết quả mong đợi | Pass |
| U297-BB-04 | POST['order']: O4 | user orga quyền submission.update_submission; submission ABC có 2 speaker role r1 (pos 0, 'A'), r2 (pos 1, 'B') | POST order=',' | 400 (id '' không hợp lệ) | Đúng như kết quả mong đợi | Pass |
