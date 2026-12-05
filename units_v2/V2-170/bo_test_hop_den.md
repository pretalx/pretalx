# Bộ kiểm thử Hộp đen hợp nhất — V2-170 (`send_outbox_mails`)

- **File nguồn:** `src/pretalx/mail/domain/queue.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_170_send_outbox_mails.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `mail_pks (số mail DRAFT khớp trong event.queued_mails)` — Kiểu/bước: `datetime (ε = 1 giây)`, `nom`: `mốc thời gian giữa khoảng hợp lệ`, Biên & cận biên: số lượng mail DRAFT: 0 (Biên), 1 (Cận biên), 2 (Cận biên).
  - ``mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng mail `DRAFT`: 0 (Biên), 1 (Cận biên), 2 (Cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `progress`, `requestor`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `mail_pks (số mail DRAFT khớp trong event.queued_mails)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: 0 mail khớp → trả về {'count': 0}; P2: ≥1 mail khớp, gửi thành công; P3: ≥1 mail khớp, có mail lỗi khi send_draft → ghi log và tiếp tục | không có | số lượng mail DRAFT: 0 (Biên), 1 (Cận biên), 2 (Cận biên) |
| `progress` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None → không gọi callback; P2: callable (current, total) → gọi sau mỗi mail | không có | Không có biên số – chỉ phân hoạch |
| `requestor` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: None; P2: đối tượng User → truyền xuống send_draft(mail, requestor=requestor) | không có | Không có biên số – chỉ phân hoạch |
| ``mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng mail `DRAFT`: 0 (Biên), 1 (Cận biên), 2 (Cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-170-BB-01` | Phân hoạch | mail_pks: P1; progress: P1; requestor: P1 | event.queued_mails không có mail DRAFT khớp | send_outbox_mails(event=ev, mail_pks=[]) | Trả về {'count': 0}, không gọi send_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-02` | Phân hoạch | mail_pks: P2; progress: P2; requestor: P2 | Có 2 mail DRAFT (pk 1, 2) | send_outbox_mails(event=ev, mail_pks=[1, 2], requestor=user, progress=cb) | Gọi send_draft 2 lần với requestor=user, gọi cb(1, 2) và cb(2, 2), trả về {'count': 2} | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-03` | Phân hoạch | mail_pks: P3; progress: P2; requestor: P1 | Có 2 mail DRAFT (pk 10, 11); mail 10 ném RuntimeError khi send_draft | send_outbox_mails(event=ev, mail_pks=[10, 11], progress=cb) | Ghi logger.exception cho mail 10, vẫn gửi mail 11, gọi cb(1, 2) và cb(2, 2), trả về {'count': 2} | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-04` | Phân hoạch | mail_pks: P2; progress: P1; requestor: P1 | Có 1 mail DRAFT (pk 5) | send_outbox_mails(event=ev, mail_pks=[5], progress=None) | Gọi send_draft(mail5, requestor=None), trả về {'count': 1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-05` | Biên | số mail DRAFT: 0 (vòng lặp 0 lần) | mails = [] | send_outbox_mails(event=ev, mail_pks=[], progress=cb) | {'count': 0}, send_draft và cb không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-06` | Cận biên | số mail DRAFT: 1 (vòng lặp 1 lần) | mails = [mail1] | send_outbox_mails(event=ev, mail_pks=[1], progress=cb) | {'count': 1}, send_draft gọi 1 lần, cb gọi [(1, 1)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-07` | Cận biên | số mail DRAFT: 2 (vòng lặp 2 lần) | mails = [mail1, mail2] | send_outbox_mails(event=ev, mail_pks=[1, 2], progress=cb) | {'count': 2}, send_draft gọi 2 lần, cb gọi [(1, 2), (2, 2)] | Đúng như kết quả mong đợi | **Pass** |
