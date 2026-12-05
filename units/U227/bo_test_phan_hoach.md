# U227 · `InfoStep.get_form_initial` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 65–75)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U227_InfoStep_get_form_initial.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| GET submission_type/track | P1: thiếu/rỗng; P2: '<pk>' số; P3: '<pk>-slug' | P4: không phải số ('abc', '-5'); P5: pk không tồn tại / thuộc event khác | pk: 0, 1, nom |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U227-BB-01 | GET submission_type/track: P1 | event có SubmissionType pk=3 | GET không tham số | result không có khóa submission_type/track (chỉ giá trị từ super) | Đúng như kết quả mong đợi | Pass |
| U227-BB-02 | GET submission_type/track: P2 | SubmissionType pk=3 thuộc event | GET ?submission_type=3 | result['submission_type'] == SubmissionType(pk=3) | Đúng như kết quả mong đợi | Pass |
| U227-BB-03 | GET submission_type/track: P3 | Track pk=5 thuộc event | GET ?track=5-security | result['track'] == Track(pk=5) | Đúng như kết quả mong đợi | Pass |
| U227-BB-04 | GET submission_type/track: P4 | - | GET ?track=abc | Không ném lỗi (ValueError bị nuốt); không có khóa track | Đúng như kết quả mong đợi | Pass |
| U227-BB-05 | GET submission_type/track: P4 | - | GET ?track=-5 | split('-')[0]=='' → ValueError bị nuốt; không có khóa track | Đúng như kết quả mong đợi | Pass |
| U227-BB-06 | GET submission_type/track: P5 | Track pk=9 thuộc event khác | GET ?track=9 | Không có khóa track | Đúng như kết quả mong đợi | Pass |
