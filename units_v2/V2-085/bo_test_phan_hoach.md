# V2-085 · `OutboxSend.single_send` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 164–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_085_OutboxSend_single_send.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``get_send_mail_exceptions(request)``, `Truy vấn `queued_mails.get(pk=...)``, ``mail.state``, ``request.headers.get("HX-Request")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``get_send_mail_exceptions(request)``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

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
