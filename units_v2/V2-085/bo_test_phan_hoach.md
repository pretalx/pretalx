# V2-085 · `OutboxSend.single_send` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 164–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_085_OutboxSend_single_send.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Truy vấn `queued_mails.get(pk=...)` | P1: Tìm thấy `mail` | P2: Ném `QueuedMail.DoesNotExist` → báo lỗi + redirect outbox | không có biên số |
| `mail.state` | P1: `QueuedMailStates.DRAFT` → tiếp tục kiểm tra gửi | P2: Khác `DRAFT` (vd `QueuedMailStates.SENT`) → báo lỗi đã gửi + redirect outbox | không có biên số |
| `get_send_mail_exceptions(request)` | P1: Rỗng `[]` → tiến hành `send_draft` | P2: Không rỗng (1+ lỗi) → ghi từng lỗi + redirect outbox | Số lượng lỗi `len(errors)`: 0, 1, 2 |
| `request.headers.get("HX-Request")` | P1: Truthy (vd `"true"`) → `HttpResponse(200)` + header `HX-Trigger: updateSidebarCount`; P2: Falsy/không có → `messages.success` + redirect outbox | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-085-BB-01 | `queued_mails.get`: P2 (`DoesNotExist`) | `queued_mails.get` ném `QueuedMail.DoesNotExist` | `OutboxSend.single_send(view, request)` | Ghi 1 `messages.error`, không gọi `send_draft`, redirect `302` tới `/orga/outbox/` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-02 | `mail.state`: P2 (`SENT`) | `mail.state = QueuedMailStates.SENT` | `OutboxSend.single_send(view, request)` | Ghi `messages.error` "This email had been sent already.", không gọi `send_draft`, redirect `302` tới `/orga/outbox/` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-03 | `mail.state`: P1; `errors`: P2 (2 lỗi) | `mail.state = DRAFT`, `get_send_mail_exceptions` trả về `["Err 1", "Err 2"]` | `OutboxSend.single_send(view, request)` | Ghi 2 `messages.error` tương ứng, không gọi `send_draft`, redirect `302` tới `/orga/outbox/` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-04 | `mail.state`: P1; `errors`: P1; `HX-Request`: P1 | `mail.state = DRAFT`, `errors=[]`, `headers={"HX-Request": "true"}` | `OutboxSend.single_send(view, request)` | Gọi `send_draft(mail, requestor=user)`, trả về `HttpResponse(200)` với `HX-Trigger == "updateSidebarCount"`, không gọi `messages.success` | Đúng như kết quả mong đợi | Pass |
| V2-085-BB-05 | `mail.state`: P1; `errors`: P1; `HX-Request`: P2 | `mail.state = DRAFT`, `errors=[]`, `headers={}` | `OutboxSend.single_send(view, request)` | Gọi `send_draft(mail, requestor=user)`, ghi `messages.success`, redirect `302` tới `/orga/outbox/` | Đúng như kết quả mong đợi | Pass |
