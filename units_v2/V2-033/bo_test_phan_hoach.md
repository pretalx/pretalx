# U096 · `send_draft` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/send.py` (dòng 53–108)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U096_send_draft.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| mail._state.adding | P1: False | P2: True → RuntimeError | không có biên số – chỉ phân hoạch |
| mail.state ban đầu | P1: DRAFT | P2: SENT/SENDING → ValidationError | không có biên số – chỉ phân hoạch |
| mail.event | P1: None (không gửi signal); P2: có event | - | không có biên số – chỉ phân hoạch |
| pre_send handler | P1: không gửi; P2: set mail.sent và state≠SENT → cập nhật SENT; P3: set state=SENDING/SENT | - | không có biên số – chỉ phân hoạch |
| task_send_draft.apply_async | P1: thành công | P2: OSError/OperationalError → mark_failed | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U096-BB-01 | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P1; pre_send handler: P1; task_send_draft.apply_async: P1 | mail đã lưu, state DRAFT, event=None, to_speakers=[S]; mock apply_async | send_draft(mail, requestor=u) | Không gửi queuedmail_pre_send/post_send; mail.state==SENDING, error_data=None, error_timestamp=None (DB); apply_async(args=[mail.pk], ignore_result=True); log_action 'pretalx.mail.sent' person=u orga=True data to_speakers=[(S.pk,S.effective_email)] | Đúng như kết quả mong đợi | Pass |
| U096-BB-02 | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P2 | mail DRAFT, event E; receiver pre_send đặt mail.sent=now(), state vẫn DRAFT | send_draft(mail) | mail.state==SENT được lưu (update_fields state,sent); apply_async KHÔNG được gọi; không log 'pretalx.mail.sent' | Đúng như kết quả mong đợi | Pass |
| U096-BB-03 | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P3 | mail DRAFT, event E; receiver đặt mail.state=SENDING, sent=None | send_draft(mail) | Return ngay; không save, không apply_async | Đúng như kết quả mong đợi | Pass |
| U096-BB-04 | mail._state.adding: P2 | QueuedMail() chưa lưu | send_draft(mail) | RuntimeError 'send_draft requires a persisted mail' | Đúng như kết quả mong đợi | Pass |
| U096-BB-05 | mail._state.adding: P1; mail.state ban đầu: P2 | mail đã lưu state=SENT | send_draft(mail) | ValidationError 'This email has been sent already. It cannot be sent again.' | Đúng như kết quả mong đợi | Pass |
| U096-BB-06 | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P1; task_send_draft.apply_async: P2 | mail DRAFT, event E; mock apply_async ném OSError('broker down') | send_draft(mail) | mail.mark_failed(exc) được gọi; không log_action; không gửi post_send | Đúng như kết quả mong đợi | Pass |
