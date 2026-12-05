# Bộ kiểm thử Hộp đen hợp nhất — V2-085 (`OutboxSend.single_send`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_085_OutboxSend_single_send.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `get_send_mail_exceptions(request)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: Số lượng lỗi `len(errors)`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Truy vấn queued_mails.get(pk=...)`, `mail.state`, `request.headers.get("HX-Request")`, `Truy vấn `queued_mails.get(pk=...)``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Truy vấn queued_mails.get(pk=...)` | int (ε = 1) | giá trị nguyên giữa miền hợp lệ | P1: Tìm thấy mail | P2: Ném QueuedMail.DoesNotExist → báo lỗi + redirect outbox | không có biên số |
| `mail.state` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: QueuedMailStates.DRAFT → tiếp tục kiểm tra gửi | P2: Khác DRAFT (vd QueuedMailStates.SENT) → báo lỗi đã gửi + redirect outbox | Không có biên số – chỉ phân hoạch |
| `get_send_mail_exceptions(request)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: Rỗng [] → tiến hành send_draft | P2: Không rỗng (1+ lỗi) → ghi từng lỗi + redirect outbox | Số lượng lỗi `len(errors)`: 0, 1, 2 |
| `request.headers.get("HX-Request")` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | P1: Truthy (vd "true") → HttpResponse(200) + header HX-Trigger: updateSidebarCount; P2: Falsy/không có → messages.success + redirect outbox | không có | Không có biên số – chỉ phân hoạch |
| `Truy vấn `queued_mails.get(pk=...)`` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-085-BB-01` | Phân hoạch | queued_mails.get: P2 (DoesNotExist) | queued_mails.get ném QueuedMail.DoesNotExist | OutboxSend.single_send(view, request) | Ghi 1 messages.error, không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-02` | Phân hoạch | mail.state: P2 (SENT) | mail.state = QueuedMailStates.SENT | OutboxSend.single_send(view, request) | Ghi messages.error "This email had been sent already.", không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-03` | Phân hoạch | mail.state: P1; errors: P2 (2 lỗi) | mail.state = DRAFT, get_send_mail_exceptions trả về ["Err 1", "Err 2"] | OutboxSend.single_send(view, request) | Ghi 2 messages.error tương ứng, không gọi send_draft, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-04` | Phân hoạch | mail.state: P1; errors: P1; HX-Request: P1 | mail.state = DRAFT, errors=[], headers={"HX-Request": "true"} | OutboxSend.single_send(view, request) | Gọi send_draft(mail, requestor=user), trả về HttpResponse(200) với HX-Trigger == "updateSidebarCount", không gọi messages.success | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-05` | Phân hoạch | mail.state: P1; errors: P1; HX-Request: P2 | mail.state = DRAFT, errors=[], headers={} | OutboxSend.single_send(view, request) | Gọi send_draft(mail, requestor=user), ghi messages.success, redirect 302 tới /orga/outbox/ | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-06` | Biên | len(errors) = 0 (min, P1) | mail.state = DRAFT, errors = [], headers = {} | OutboxSend.single_send(view, request) | Không có messages.error, gọi send_draft, ghi messages.success, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-07` | Cận biên | len(errors) = 1 (min+1, P2) | mail.state = DRAFT, errors = ["Err 1"] | OutboxSend.single_send(view, request) | Ghi đúng 1 messages.error("Err 1"), không gọi send_draft, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
| `V2-085-BB-08` | Cận biên | len(errors) = 2 (nhiều lỗi, P2) | mail.state = DRAFT, errors = ["Err 1", "Err 2"] | OutboxSend.single_send(view, request) | Ghi đúng 2 messages.error ("Err 1", "Err 2"), không gọi send_draft, redirect 302 | Đúng như kết quả mong đợi | **Pass** |
