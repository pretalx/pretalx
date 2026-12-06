# Kiểm thử Hộp đen hợp nhất — V2-096 (`send_state_mail`)

- **File nguồn:** `src/pretalx/submission/domain/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_096_send_state_mail.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách diễn giả (`submission.sorted_speakers`) | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | `0` (biên rỗng, không thể < 0), `1` (cận biên `0+1`), `2` (cận biên `0+2`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái bài nộp (`submission.state`), Mã tài khoản diễn giả (`speaker.user_id`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái bài nộp (`submission.state`) | P1: SubmissionStates.ACCEPTED → mẫu SUBMISSION_ACCEPT; P2: SubmissionStates.REJECTED → mẫu SUBMISSION_REJECT; P3: trạng thái khác (vd. SUBMITTED, CONFIRMED) → thoát sớm, không gửi mail | — |
| Danh sách diễn giả (`submission.sorted_speakers`) | P1: danh sách rỗng ([]); P2: danh sách không rỗng (≥1 diễn giả) | — |
| Mã tài khoản diễn giả (`speaker.user_id`) | P1: có user_id (truthy) → tạo và lưu nháp; P2: None / falsy (diễn giả quản lý hộ) → bỏ qua | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-096-BB-01` | Phân hoạch | state: P3 (SUBMITTED) | submission.state=SubmissionStates.SUBMITTED | send_state_mail(submission) | Trả về None, không gọi mail_template_by_role, render_template_to_mail, save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-02` | Phân hoạch | state: P1 (ACCEPTED); sorted_speakers: P2; user_id: P1 | 1 diễn giả có user_id=10 | send_state_mail(submission) | Gọi mail_template_by_role(event, SUBMISSION_ACCEPT), render mail với locale/context đúng và gọi save_draft 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-03` | Phân hoạch | state: P2 (REJECTED); sorted_speakers: P2; user_id: P1 | 1 diễn giả có user_id=20 | send_state_mail(submission) | Gọi mail_template_by_role(event, SUBMISSION_REJECT), render mail và gọi save_draft 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-04` | Phân hoạch | state: P1 (ACCEPTED); sorted_speakers: P2; user_id: P2 (None) | 1 diễn giả managed (user_id=None) | send_state_mail(submission) | Gọi mail_template_by_role, bỏ qua diễn giả, không gọi render_template_to_mail và save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-05` | Phân hoạch | state: P2 (REJECTED); sorted_speakers: P2; user_id: hỗn hợp P1 & P2 | 2 diễn giả: [spk_managed(user_id=None), spk_real(user_id=5)] | send_state_mail(submission) | Bỏ qua spk_managed, chỉ render và gọi save_draft 1 lần cho spk_real | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-06` | Biên | len(submission.sorted_speakers) == 0 (vòng lặp 0 lần) | state=ACCEPTED, sorted_speakers=[] | send_state_mail(submission) | Gọi mail_template_by_role, 0 lần gọi render_template_to_mail và save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-07` | Cận biên | len(submission.sorted_speakers) == 1 (0 + 1, vòng lặp 1 lần) | state=ACCEPTED, sorted_speakers=[spk1(user_id=1)] | send_state_mail(submission) | Gọi render_template_to_mail và save_draft đúng 1 lần cho spk1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-08` | Cận biên | len(submission.sorted_speakers) == 2 (1 + 1, vòng lặp 2 lần) | state=ACCEPTED, sorted_speakers=[spk1(user_id=1), spk2(user_id=2)] | send_state_mail(submission) | Gọi render_template_to_mail và save_draft đúng 2 lần cho spk1, spk2 | Đúng như kết quả mong đợi | **Pass** |
