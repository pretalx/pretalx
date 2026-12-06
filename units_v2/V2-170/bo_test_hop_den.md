# Kiểm thử Hộp đen hợp nhất — V2-170 (`send_outbox_mails`)

- **File nguồn:** `src/pretalx/mail/domain/queue.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_170_send_outbox_mails.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số email nháp khớp với mail_pks | Số lượng phần tử (bước nhảy 1) | 2 email | 0 (không có mail khớp, không thể < 0), 1 (1 mail), 2 (2 mail) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện chứa hàng đợi email (`event`), Hàm theo dõi tiến trình (`progress`), Người yêu cầu gửi (`requestor`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách mã mail cần gửi (mail_pks) | P1: không khớp email nháp nào (0 mail) → trả về {'count': 0}; P2: khớp ít nhất 1 email nháp và gửi thành công; P3: khớp ít nhất 1 email nháp nhưng có email lỗi khi gửi → ghi log và tiếp tục gửi email sau | Không có |
| Sự kiện chứa hàng đợi email (event) | P1: đối tượng sự kiện có danh sách queued_mails hỗ trợ lọc trạng thái DRAFT | Không có |
| Hàm theo dõi tiến trình (progress) | P1: None → không gọi hàm báo tiến trình; P2: hàm callback hợp lệ → gọi (current/total) sau mỗi email | Không có |
| Người yêu cầu gửi (requestor) | P1: None; P2: đối tượng người dùng → truyền tiếp xuống send_draft | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-170-BB-01` | Phân hoạch | mail_pks: P1; progress: P1; requestor: P1 | event.queued_mails không có mail DRAFT khớp | send_outbox_mails(event=ev, mail_pks=[]) | Trả về {'count': 0}, không gọi send_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-02` | Phân hoạch | mail_pks: P2; progress: P2; requestor: P2 | Có 2 mail DRAFT (pk 1, 2) | send_outbox_mails(event=ev, mail_pks=[1, 2], requestor=user, progress=cb) | Gọi send_draft 2 lần với requestor=user, gọi cb(1, 2) và cb(2, 2), trả về {'count': 2} | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-03` | Phân hoạch | mail_pks: P3; progress: P2; requestor: P1 | Có 2 mail DRAFT (pk 10, 11); mail 10 ném RuntimeError khi send_draft | send_outbox_mails(event=ev, mail_pks=[10, 11], progress=cb) | Ghi logger.exception cho mail 10, vẫn gửi mail 11, gọi cb(1, 2) và cb(2, 2), trả về {'count': 2} | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-04` | Phân hoạch | mail_pks: P2; progress: P1; requestor: P1 | Có 1 mail DRAFT (pk 5) | send_outbox_mails(event=ev, mail_pks=[5], progress=None) | Gọi send_draft(mail5, requestor=None), trả về {'count': 1} | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-05` | Biên | số mail DRAFT: 0 (vòng lặp 0 lần) | mails = [] | send_outbox_mails(event=ev, mail_pks=[], progress=cb) | {'count': 0}, send_draft và cb không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-06` | Cận biên | số mail DRAFT: 1 (vòng lặp 1 lần) | mails = [mail1] | send_outbox_mails(event=ev, mail_pks=[1], progress=cb) | {'count': 1}, send_draft gọi 1 lần, cb gọi [(1, 1)] | Đúng như kết quả mong đợi | **Pass** |
| `V2-170-BB-07` | Cận biên | số mail DRAFT: 2 (vòng lặp 2 lần) | mails = [mail1, mail2] | send_outbox_mails(event=ev, mail_pks=[1, 2], progress=cb) | {'count': 2}, send_draft gọi 2 lần, cb gọi [(1, 2), (2, 2)] | Đúng như kết quả mong đợi | **Pass** |
