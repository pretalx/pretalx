# Kiểm thử Hộp đen hợp nhất — V2-033 (`send_draft`)

- **File nguồn:** `src/pretalx/mail/domain/send.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_033_send_draft.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mail._state.adding | P1: False | P2: True → RuntimeError |
| Mail.state ban đầu | P1: DRAFT | P2: SENT/SENDING → ValidationError |
| Mail.event | P1: None (không gửi signal); P2: có event | — |
| Pre_send handler | P1: không gửi; P2: set mail.sent và state≠SENT → cập nhật SENT; P3: set state=SENDING/SENT | — |
| Task_send_draft.apply_async | P1: thành công | P2: OSError/OperationalError → mark_failed |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-033-BB-01` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P1; pre_send handler: P1; task_send_draft.apply_async: P1 | mail đã lưu, state DRAFT, event=None, to_speakers=[S]; mock apply_async | send_draft(mail, requestor=u) | Không gửi queuedmail_pre_send/post_send; mail.state==SENDING, error_data=None, error_timestamp=None (DB); apply_async(args=[mail.pk], ignore_result=True); log_action 'pretalx.mail.sent' person=u orga=True data to_speakers=[(S.pk,S.effective_email)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-02` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P2 | mail DRAFT, event E; receiver pre_send đặt mail.sent=now(), state vẫn DRAFT | send_draft(mail) | mail.state==SENT được lưu (update_fields state,sent); apply_async KHÔNG được gọi; không log 'pretalx.mail.sent' | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-03` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P3 | mail DRAFT, event E; receiver đặt mail.state=SENDING, sent=None | send_draft(mail) | Return ngay; không save, không apply_async | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-04` | Phân hoạch | mail._state.adding: P2 | QueuedMail() chưa lưu | send_draft(mail) | RuntimeError 'send_draft requires a persisted mail' | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-05` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P2 | mail đã lưu state=SENT | send_draft(mail) | ValidationError 'This email has been sent already. It cannot be sent again.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-033-BB-06` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P1; task_send_draft.apply_async: P2 | mail DRAFT, event E; mock apply_async ném OSError('broker down') | send_draft(mail) | mail.mark_failed(exc) được gọi; không log_action; không gửi post_send | Đúng như kết quả mong đợi | **Pass** |
