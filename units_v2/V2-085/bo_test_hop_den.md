# Kiểm thử Hộp đen hợp nhất — V2-085 (`OutboxSend.single_send`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_085_OutboxSend_single_send.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Get_send_mail_exceptions(request) | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | Số lượng lỗi `len(errors)`: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Truy vấn queued_mails.get(pk=...), Mail.state, Request.headers.get("HX-Request").

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Truy vấn queued_mails.get(pk=...) | P1: Tìm thấy mail | P2: Ném QueuedMail.DoesNotExist → báo lỗi + redirect outbox |
| Mail.state | P1: QueuedMailStates.DRAFT → tiếp tục kiểm tra gửi | P2: Khác DRAFT (vd QueuedMailStates.SENT) → báo lỗi đã gửi + redirect outbox |
| Get_send_mail_exceptions(request) | P1: Rỗng [] → tiến hành send_draft | P2: Không rỗng (1+ lỗi) → ghi từng lỗi + redirect outbox |
| Request.headers.get("HX-Request") | P1: Truthy (vd "true") → HttpResponse(200) + header HX-Trigger: updateSidebarCount; P2: Falsy/không có → messages.success + redirect outbox | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-085-BB-01` | Phân hoạch | queued_mails.get: P2 (DoesNotExist) | queued_mails.get ném QueuedMail.DoesNotExist | OutboxSend.single_send(view, request) | Ghi 1 messages.error, không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-02` | Phân hoạch | mail.state: P2 (SENT) | mail.state = QueuedMailStates.SENT | OutboxSend.single_send(view, request) | Ghi messages.error "This email had been sent already.", không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-03` | Phân hoạch | mail.state: P1; errors: P2 (2 lỗi) | mail.state = DRAFT, get_send_mail_exceptions trả về ["Err 1", "Err 2"] | OutboxSend.single_send(view, request) | Ghi 2 messages.error tương ứng, không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-04` | Phân hoạch | mail.state: P1; errors: P1; HX-Request: P1 | mail.state = DRAFT, errors=[], headers={"HX-Request": "true"} | OutboxSend.single_send(view, request) | Gọi send_draft(mail, requestor=user), trả về HttpResponse(200) với HX-Trigger == "updateSidebarCount", không gọi messages.success | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-05` | Phân hoạch | mail.state: P1; errors: P1; HX-Request: P2 | mail.state = DRAFT, errors=[], headers={} | OutboxSend.single_send(view, request) | Gọi send_draft(mail, requestor=user), ghi messages.success, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-06` | Biên | len(errors) = 0 (min, P1) | mail.state = DRAFT, errors = [], headers = {} | OutboxSend.single_send(view, request) | Không có messages.error, gọi send_draft, ghi messages.success, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-07` | Cận biên | len(errors) = 1 (min+1, P2) | mail.state = DRAFT, errors = ["Err 1"] | OutboxSend.single_send(view, request) | Ghi đúng 1 messages.error("Err 1"), không gọi send_draft, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-08` | Cận biên | len(errors) = 2 (nhiều lỗi, P2) | mail.state = DRAFT, errors = ["Err 1", "Err 2"] | OutboxSend.single_send(view, request) | Ghi đúng 2 messages.error ("Err 1", "Err 2"), không gọi send_draft, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
