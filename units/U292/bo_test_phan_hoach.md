# U292 · `ReviewSubmission.qform` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 622–631)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U292_ReviewSubmission_qform.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.method | M1: POST (bind data+files); M2: GET/khác (unbound) | - | không có biên số – chỉ phân hoạch |
| self.object (review của user) | R1: None; R2: review đã có | - | không có biên số – chỉ phân hoạch |
| self.read_only | O1: False; O2: True (user là speaker / không có quyền) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U292-BB-01 | request.method: M2; self.object: R1; read_only: O1 | event E có reviewer question Q1; submission ABC; user reviewer U; U chưa review ABC | GET trang review ABC, truy cập view.qform | QuestionsForm với target='reviewer', event=E, speaker=U, review=None, read_only=False; is_bound=False (data=None, files=None) | Đúng như kết quả mong đợi | Pass |
| U292-BB-02 | request.method: M1; self.object: R2; read_only: O2 | event E có reviewer question Q1; submission ABC; user reviewer U đã có review R của ABC; review phase hiện tại không cho sửa review (U không có quyền submission.update_review → read_only=True) | POST question_<Q1>='answer', truy cập view.qform | QuestionsForm target='reviewer', event=E, speaker=U; is_bound=True, data là request.POST, files là request.FILES; qform.review == R; qform.read_only=True | Đúng như kết quả mong đợi | Pass |
