# U252 · `is_deletable_speaker_profile` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/rules.py` (dòng 45–55)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U252_is_deletable_speaker_profile.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| obj | P1: SpeakerProfile | P2: kiểu khác (User/None) | không có biên số – chỉ phân hoạch |
| obj.is_managed (user_id None) | P1: True | P2: False | không có biên số – chỉ phân hoạch |
| Input [user, obj] → submission_count (annotate) | P1: 0; P2: >0; P3: không annotate → query | - | 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U252-BB-01 | obj: P1; obj.is_managed (user_id None): P1; submission_count (annotate): P3 | profile managed (user None), không annotate submission_count, không có submission | is_deletable_speaker_profile(user, profile) | True (submissions.exists() False) | Đúng như kết quả mong đợi | Pass |
| U252-BB-02 | obj: P1; obj.is_managed (user_id None): P1; submission_count (annotate): P2 | profile managed, annotate submission_count=3 | is_deletable_speaker_profile(user, profile) | False | Đúng như kết quả mong đợi | Pass |
| U252-BB-03 | obj: P2 | - | is_deletable_speaker_profile(user, some_user) | False | Đúng như kết quả mong đợi | Pass |
| U252-BB-04 | obj.is_managed (user_id None): P2 | profile có user (không managed) | is_deletable_speaker_profile(user, profile) | False | Đúng như kết quả mong đợi | Pass |
