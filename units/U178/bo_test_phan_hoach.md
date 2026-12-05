# U178 · `InfoForm.clean_additional_speaker` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 284–308)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U178_InfoForm_clean_additional_speaker.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → emails (additional_speaker) | P1: rỗng; P2: >=1 email | - | số email: 0, 1, nhiều |
| instance._state.adding | P1: True (current=1,pending=0); P2: False (đếm từ DB) | - | không có biên số – chỉ phân hoạch |
| email đã được mời (so sánh không phân biệt hoa thường) | P1: chưa mời; P2: đã mời | - | không có biên số – chỉ phân hoạch |
| tổng current+pending+new so với max_speakers | P1: <= max | P2: > max | max=3: tổng 2, 3, 4 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U178-BB-01 | emails: P1 | - | additional_speaker=[] | Trả về []; không validate | Đúng như kết quả mong đợi | Pass |
| U178-BB-02 | emails: P2; adding: P1; tổng: P1 | max_speakers=3, submission mới | emails=['a@x'] | 1+0+1=2 <= 3 -> hợp lệ; trả về emails | Đúng như kết quả mong đợi | Pass |
| U178-BB-03 | emails: P2; adding: P2; đã mời: P2; tổng: P1 | draft đã lưu: 1 speaker, invitation 'A@x'; max=2 | emails=['a@x'] | new_count=0 -> không validate; trả về emails | Đúng như kết quả mong đợi | Pass |
| U178-BB-04 | emails: P2; adding: P2; đã mời: P1; tổng: P1 | draft đã lưu: 1 speaker, 0 invitation; max=3 | emails=['new@x'] | 1+0+1=2 <= 3 -> hợp lệ; trả về emails | Đúng như kết quả mong đợi | Pass |
| U178-BB-05 | tổng: P2 | 1 speaker, 1 invitation; max=2 | emails=['new@x'] | 1+1+1=3>2 -> ValidationError 'Currently: 1 speaker(s) and 1 pending invitation(s).' | Đúng như kết quả mong đợi | Pass |
