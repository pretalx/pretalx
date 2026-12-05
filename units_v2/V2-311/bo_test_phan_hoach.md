# U213 · `can_view_speaker_names` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/rules.py` (dòng 8–18)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U213_can_view_speaker_names.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| đội reviewer của user trong event | P1: không có team; P2: tất cả team force_hide_speaker_names=True; P3: có ít nhất 1 team không force_hide | - | số team: 0, 1, 2 |
| Input [user, obj] → event.active_review_phase | P1: None; P2: phase.can_see_speaker_names=True; P3: =False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U213-BB-01 | đội reviewer của user trong event: P1; event.active_review_phase: P3 | user không thuộc team reviewer; phase active can_see_speaker_names=False | can_view_speaker_names(user, submission) | False | Đúng như kết quả mong đợi | Pass |
| U213-BB-02 | đội reviewer của user trong event: P2; event.active_review_phase: P2 | user ở 1 team reviewer force_hide_speaker_names=True; phase active can_see_speaker_names=True | can_view_speaker_names(user, submission) | False (mọi team đều force_hide, bỏ qua phase) | Đúng như kết quả mong đợi | Pass |
| U213-BB-03 | đội reviewer của user trong event: P3; event.active_review_phase: P1 | user ở 1 team reviewer force_hide=False; không có review phase active | can_view_speaker_names(user, submission) | False | Đúng như kết quả mong đợi | Pass |
