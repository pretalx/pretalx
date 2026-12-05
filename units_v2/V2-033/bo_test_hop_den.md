# Bộ kiểm thử Hộp đen hợp nhất — V2-033 (`send_draft`)

- **File nguồn:** `src/pretalx/mail/domain/send.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_033_send_draft.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `mail._state.adding`, `mail.state ban đầu`, `mail.event`, `pre_send handler`, `task_send_draft.apply_async`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `mail._state.adding` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False | P2: True → RuntimeError | không có biên số – chỉ phân hoạch |
| `mail.state ban đầu` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: DRAFT | P2: SENT/SENDING → ValidationError | không có biên số – chỉ phân hoạch |
| `mail.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (không gửi signal); P2: có event | - | không có biên số – chỉ phân hoạch |
| `pre_send handler` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: không gửi; P2: set mail.sent và state≠SENT → cập nhật SENT; P3: set state=SENDING/SENT | - | không có biên số – chỉ phân hoạch |
| `task_send_draft.apply_async` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: thành công | P2: OSError/OperationalError → mark_failed | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U096-BB-01` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P1; pre_send handler: P1; task_send_draft.apply_async: P1 | mail đã lưu, state DRAFT, event=None, to_speakers=[S]; mock apply_async | send_draft(mail, requestor=u) | Không gửi queuedmail_pre_send/post_send; mail.state==SENDING, error_data=None, error_timestamp=None (DB); apply_async(args=[mail.pk], ignore_result=True); log_action 'pretalx.mail.sent' person=u orga=True data to_speakers=[(S.pk,S.effective_email)] | Đúng như kết quả mong đợi | **Pass** |
| `U096-BB-02` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P2 | mail DRAFT, event E; receiver pre_send đặt mail.sent=now(), state vẫn DRAFT | send_draft(mail) | mail.state==SENT được lưu (update_fields state,sent); apply_async KHÔNG được gọi; không log 'pretalx.mail.sent' | Đúng như kết quả mong đợi | **Pass** |
| `U096-BB-03` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P3 | mail DRAFT, event E; receiver đặt mail.state=SENDING, sent=None | send_draft(mail) | Return ngay; không save, không apply_async | Đúng như kết quả mong đợi | **Pass** |
| `U096-BB-04` | Phân hoạch | mail._state.adding: P2 | QueuedMail() chưa lưu | send_draft(mail) | RuntimeError 'send_draft requires a persisted mail' | Đúng như kết quả mong đợi | **Pass** |
| `U096-BB-05` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P2 | mail đã lưu state=SENT | send_draft(mail) | ValidationError 'This email has been sent already. It cannot be sent again.' | Đúng như kết quả mong đợi | **Pass** |
| `U096-BB-06` | Phân hoạch | mail._state.adding: P1; mail.state ban đầu: P1; mail.event: P2; pre_send handler: P1; task_send_draft.apply_async: P2 | mail DRAFT, event E; mock apply_async ném OSError('broker down') | send_draft(mail) | mail.mark_failed(exc) được gọi; không log_action; không gửi post_send | Đúng như kết quả mong đợi | **Pass** |
