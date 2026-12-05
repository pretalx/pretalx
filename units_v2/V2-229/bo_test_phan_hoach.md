# V2-229 · `SubmissionsListView.drafts` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 249–259)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_229_SubmissionsListView_drafts.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.event` & `self.request.user` | P1: đối tượng `event` và `user` hợp lệ | không có | không có biên số – chỉ phân hoạch |
| Danh sách bản nháp trả về từ truy vấn | P1: rỗng (`0` phần tử); P2: không rỗng (`>= 1` phần tử) | không có | số phần tử: `0` (biên), `1` và `2` (cận biên vòng lặp) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-229-BB-01 | request: P1; drafts: P1 | stub `Submission.all_objects.filter(...).with_cfp_page_data()` trả về `[]` | `view.drafts` | Lọc với `event=request.event, speakers__user=request.user, state=SubmissionStates.DRAFT`; trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-229-BB-02 | request: P1; drafts: P2 | stub trả về `[d1, d2]` (có `event=None`) | `view.drafts` | Trả về `[d1, d2]` với `d1.event is request.event` và `d2.event is request.event` | Đúng như kết quả mong đợi | Pass |
