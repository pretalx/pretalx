# U049 · `set_submission_state` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 190–265)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U049_set_submission_state.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [submission, new_state, person, orga, from_pending] → previous (submission.state) | P1: = new_state; P2: DRAFT/None; P3: SUBMITTED; P4: ACCEPTED; P5: CONFIRMED; P6: REJECTED/CANCELED/WITHDRAWN | - | không có biên số – chỉ phân hoạch |
| new_state | P1: SUBMITTED; P2: ACCEPTED; P3: CONFIRMED; P4: REJECTED; P5: CANCELED/WITHDRAWN | P6: DRAFT (không có trong log_actions); P7: giá trị ngoài enum | không có biên số – chỉ phân hoạch |
| phản hồi before_submission_state_change | P1: không veto | P2: veto (SubmissionError) | không có biên số – chỉ phân hoạch |
| person / orga / from_pending | P1: mặc định; P2: có person, orga=True, from_pending=True | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U049-BB-01 | previous: P1; new_state: P2; person/orga/from_pending: P1 | submission state=accepted, pending_state=rejected | new_state='accepted' | Chỉ pending_state về None; không gửi signal, không log, không mail | Đúng như kết quả mong đợi | Pass |
| U049-BB-02 | previous: P2; new_state: P1; person/orga/from_pending: P1 | submission state=draft | new_state='submitted' | state=submitted; KHÔNG gửi before signal, KHÔNG log, KHÔNG mail; gửi submission_state_change(old_state=None) | Đúng như kết quả mong đợi | Pass |
| U049-BB-03 | previous: P3; new_state: P2; veto: P1; person/orga/from_pending: P2 | state=submitted, pending_state=accepted, is_featured=True; receiver không veto | new_state='accepted', person=orga, orga=True, from_pending=True | state=accepted, pending_state=None; is_featured giữ True; log '.accept' person=orga, orga=True, data={'previous':'submitted','from_pending':True}; gửi mail quyết định; on_commit invalidate schedule; slot wip được tạo | Đúng như kết quả mong đợi | Pass |
| U049-BB-04 | previous: P3; new_state: P4; veto: P1; person/orga/from_pending: P1 | state=submitted, is_featured=True | new_state='rejected' | state=rejected, is_featured=False; log '.reject'; gửi mail từ chối | Đúng như kết quả mong đợi | Pass |
| U049-BB-05 | previous: P4; new_state: P5; veto: P1 | state=accepted, is_featured=True | new_state='withdrawn' | is_featured=False; log '.withdraw'; không gửi mail quyết định; invalidate schedule (previous accepted) | Đúng như kết quả mong đợi | Pass |
| U049-BB-06 | previous: P5; new_state: P2; veto: P1 | state=confirmed | new_state='accepted' | state=accepted; log '.accept'; KHÔNG gửi mail (previous=confirmed) | Đúng như kết quả mong đợi | Pass |
| U049-BB-07 | previous: P4; new_state: P3; veto: P1 | state=accepted | new_state='confirmed' | state=confirmed; log '.confirm'; không mail | Đúng như kết quả mong đợi | Pass |
| U049-BB-08 | previous: P6; new_state: P1; veto: P1 | state=rejected | new_state='submitted' | Không phải initial submit -> gửi before signal; log '.make_submitted'; không mail | Đúng như kết quả mong đợi | Pass |
| U049-BB-09 | veto: P2 | state=submitted; receiver trả SubmissionError('blocked') | new_state='accepted' | Raise SubmissionError('blocked'); DB state vẫn submitted | Đúng như kết quả mong đợi | Pass |
| U049-BB-10 | new_state: P6 | state=submitted | new_state='draft' | Mong đợi: hoặc bị từ chối bằng SubmissionError rõ ràng; thực tế log_actions['draft'] -> KeyError sau khi đã save state=draft [NGHI LỖI: KeyError 'draft' trong SubmissionStates.log_actions, state đã được lưu trước khi lỗi] | XFAIL (NGHI LỖI: KeyError 'draft' trong log_actions, state đã lưu trước khi lỗi) | XFAIL |
| U049-BB-11 | new_state: P7 | state=submitted; receiver không veto | new_state='foo' (ngoài SubmissionStates) | Mong đợi: bị từ chối với lỗi rõ ràng; thực tế state='foo' được save (không validate choices) rồi log_actions['foo'] -> KeyError [NGHI LỖI: không kiểm tra new_state hợp lệ, state rác được lưu trước khi lỗi] | XFAIL (NGHI LỖI: không kiểm tra new_state hợp lệ, state rác được lưu rồi KeyError) | XFAIL |
