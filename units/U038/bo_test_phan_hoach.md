# U038 · `Submission.editable` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 353–393)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U038_Submission_editable.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: có | P2: chưa gán (ObjectDoesNotExist) -> True | không có biên số – chỉ phân hoạch |
| self.submission_type.deadline / self.event.cfp.deadline (so với now) | P1: None; P2: now <= deadline | P3: now > deadline | now=T: deadline=T-1s, T, T+1s |
| state | P1: DRAFT; P2: SUBMITTED; P3: ACCEPTED/CONFIRMED; P4: REJECTED/CANCELED/WITHDRAWN | - | không có biên số – chỉ phân hoạch |
| self.access_code (khi self.state=DRAFT) | P1: None; P2: có và time_valid; P3: có nhưng hết hạn | - | không có biên số – chỉ phân hoạch |
| track/type requires_access_code | P1: không yêu cầu; P2: yêu cầu | - | không có biên số – chỉ phân hoạch |
| feature flag speakers_can_edit_submissions | P1: bật; P2: tắt | - | không có biên số – chỉ phân hoạch |
| active_review_phase.speakers_can_change_submissions | P1: None phase; P2: True; P3: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U038-BB-01 | self.event: P1; deadline: P1; state: P1; access_code: P1; requires_access_code: P1 | state=draft, không deadline | editable | True | Đúng như kết quả mong đợi | Pass |
| U038-BB-02 | self.event: P1; deadline: P2; state: P1; access_code: P2; requires_access_code: P2 | state=draft; type.requires_access_code=True; access code valid_until=now+1 ngày; deadline=now+1 ngày | editable | True | Đúng như kết quả mong đợi | Pass |
| U038-BB-03 | state: P1; deadline: P1; requires_access_code: P2; access_code: P3 | track.requires_access_code=True; code valid_until=T-1s | editable | False | Đúng như kết quả mong đợi | Pass |
| U038-BB-04 | state: P1; deadline: P1; requires_access_code: P2; access_code: P1 | type.requires_access_code=True; draft không code | editable | False | Đúng như kết quả mong đợi | Pass |
| U038-BB-05 | state: P1; deadline: P2; access_code: P1; requires_access_code: P1 | type.deadline=T+1 ngày, cfp.deadline=T-1 ngày; draft | editable | True (dùng type.deadline) | Đúng như kết quả mong đợi | Pass |
| U038-BB-06 | state: P2; deadline: P2; speakers_can_edit_submissions: P1 | flag bật; deadline=T+1 ngày | editable | True | Đúng như kết quả mong đợi | Pass |
| U038-BB-07 | state: P3; deadline: P1; speakers_can_edit_submissions: P1 | flag bật; state=confirmed; không deadline | editable | True | Đúng như kết quả mong đợi | Pass |
| U038-BB-08 | state: P4; speakers_can_edit_submissions: P1 | flag bật; state=rejected | editable | False | Đúng như kết quả mong đợi | Pass |
| U038-BB-09 | state: P2; speakers_can_edit_submissions: P2 | state=submitted, flag tắt | editable | False | Đúng như kết quả mong đợi | Pass |
| U038-BB-10 | self.event: P2 | Submission() chưa gán event | submission.editable | True | Đúng như kết quả mong đợi | Pass |
| U038-BB-11 | deadline: P3 | state=draft; không access code, không yêu cầu code; cfp.deadline=now-1 ngày | editable | False | Đúng như kết quả mong đợi | Pass |
| U038-BB-12 | state: P1; access_code: P2; deadline: P3 | draft có access code valid_until=T+1 ngày; deadline đã qua | editable | True (access code bỏ qua deadline) | Đúng như kết quả mong đợi | Pass |
| U038-BB-13 | state: P2; deadline: P3; active_review_phase: P2 | deadline đã qua; phase active speakers_can_change_submissions=True | editable | True | Đúng như kết quả mong đợi | Pass |
| U038-BB-14 | state: P2; deadline: P3; active_review_phase: P1 | deadline qua, không phase active | editable | Falsy (None) [NGHI LỖI: trả về None thay vì bool False trái chú thích -> bool] | XFAIL (NGHI LỖI: trả về None thay vì bool False trái chú thích -> bool) | XFAIL |
| U038-BB-15 | state: P2; deadline: P3; active_review_phase: P3 | phase speakers_can_change_submissions=False | editable | False | Đúng như kết quả mong đợi | Pass |
