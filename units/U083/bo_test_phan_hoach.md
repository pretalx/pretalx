# U083 · `available_submission_types_for_submitter` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 685–724)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U083_available_submission_types_for_submitter.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance | P1: None; P2: đang adding; P3: đã lưu, state=SUBMITTED & cfp mở; P4: đã lưu, state khác SUBMITTED; P5: đã lưu, SUBMITTED nhưng cfp đóng | - | không có biên số – chỉ phân hoạch |
| access_code | P1: None; P2: có, có submission_types riêng; P3: có, không gắn type | - | không có biên số – chỉ phân hoạch |
| SubmissionType.requires_access_code | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| event.cfp.deadline (so với now) | P1: None; P2: >= now (mở); P3: < now (đóng) | - | now=T: deadline=T-1s, T, T+1s |
| SubmissionType.deadline (so với now) | P1: None; P2: >= now; P3: < now | - | now=T: type.deadline=T-1s, T, T+1s |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U083-BB-01 | instance: P1; access_code: P1; requires_access_code: P2; cfp.deadline: P1; type.deadline: P1 | cfp.deadline=None; ST1 không cần code, deadline=None; ST3 requires_access_code=True | access_code=None, instance=None | Trả về ([ST1], False) (ST3 bị loại vì cần code) | Đúng như kết quả mong đợi | Pass |
| U083-BB-02 | instance: P2; access_code: P1; requires_access_code: P1; cfp.deadline: P2; type.deadline: P3 | cfp.deadline=now+1 ngày; ST1 deadline=None; ST2 deadline=now-1 ngày; instance mới (adding) type=ST2 | access_code=None, instance=new_inst | Trả về ([ST1], False) (ST2 hết hạn bị loại, không được thêm vì instance đang adding) | Đúng như kết quả mong đợi | Pass |
| U083-BB-03 | instance: P3; access_code: P1; cfp.deadline: P2; type.deadline: P2 | cfp mở (deadline=now+1 ngày); ST1 deadline=now+1 ngày; ST2 deadline đã qua; instance đã lưu state=submitted type=ST2 | access_code=None, instance=inst | Trả về ([ST1,ST2], False) (luôn giữ type hiện tại của instance) | Đúng như kết quả mong đợi | Pass |
| U083-BB-04 | instance: P4; access_code: P1 | event types ST1,ST2; instance đã lưu state=accepted, type=ST1 | access_code=None, instance=inst | Trả về ([ST1], False) | Đúng như kết quả mong đợi | Pass |
| U083-BB-05 | instance: P5 | instance state=submitted type=ST2; cfp.deadline đã qua | instance=inst | Trả về ([ST2], False) | Đúng như kết quả mong đợi | Pass |
| U083-BB-06 | access_code: P2; instance: P1 | AC.submission_types={ST3 (requires_access_code=True)} | access_code=AC, instance=None | Trả về ([ST3], True) | Đúng như kết quả mong đợi | Pass |
| U083-BB-07 | access_code: P3; instance: P1 | ST1 (không cần code), ST3 (requires_access_code=True); AC không gắn type | access_code=AC | Trả về ([ST1], False) (bỏ qua deadline) | Đúng như kết quả mong đợi | Pass |
| U083-BB-08 | instance: P1; access_code: P1; cfp.deadline: P3; type.deadline: P2 | cfp.deadline=now-1 ngày (đóng); ST1 deadline=None; ST2 deadline=now+1 ngày | access_code=None, instance=None | Trả về ([ST2], False) (CfP đóng: chỉ type có deadline>=now) | Đúng như kết quả mong đợi | Pass |
