# Bộ kiểm thử Hộp đen hợp nhất — V2-096 (`send_state_mail`)

- **File nguồn:** `src/pretalx/submission/domain/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_096_send_state_mail.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `submission.sorted_speakers` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `sorted_speakers`: `0` (Biên), `1` (Cận biên), `2` (Cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `submission.state`, `speaker.user_id`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `submission.state` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: SubmissionStates.ACCEPTED → role SUBMISSION_ACCEPT; P2: SubmissionStates.REJECTED → role SUBMISSION_REJECT; P3: trạng thái khác (vd. SUBMITTED, CONFIRMED) → thoát sớm, không gửi mail | — | Không có biên số – chỉ phân hoạch |
| `submission.sorted_speakers` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng ([]); P2: danh sách không rỗng (≥1 diễn giả) | — | số phần tử `sorted_speakers`: `0` (Biên), `1` (Cận biên), `2` (Cận biên) |
| `speaker.user_id` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: có user_id (truthy) → render và lưu draft; P2: None / falsy (managed speaker) → bỏ qua | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-096-BB-01` | Phân hoạch | state: P3 (SUBMITTED) | submission.state=SubmissionStates.SUBMITTED | send_state_mail(submission) | Trả về None, không gọi mail_template_by_role, render_template_to_mail, save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-02` | Phân hoạch | state: P1 (ACCEPTED); sorted_speakers: P2; user_id: P1 | 1 diễn giả có user_id=10 | send_state_mail(submission) | Gọi mail_template_by_role(event, SUBMISSION_ACCEPT), render mail với locale/context đúng và gọi save_draft 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-03` | Phân hoạch | state: P2 (REJECTED); sorted_speakers: P2; user_id: P1 | 1 diễn giả có user_id=20 | send_state_mail(submission) | Gọi mail_template_by_role(event, SUBMISSION_REJECT), render mail và gọi save_draft 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-04` | Phân hoạch | state: P1 (ACCEPTED); sorted_speakers: P2; user_id: P2 (None) | 1 diễn giả managed (user_id=None) | send_state_mail(submission) | Gọi mail_template_by_role, bỏ qua diễn giả, không gọi render_template_to_mail và save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-05` | Phân hoạch | state: P2 (REJECTED); sorted_speakers: P2; user_id: hỗn hợp P1 & P2 | 2 diễn giả: [spk_managed(user_id=None), spk_real(user_id=5)] | send_state_mail(submission) | Bỏ qua spk_managed, chỉ render và gọi save_draft 1 lần cho spk_real | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-06` | Biên | len(submission.sorted_speakers) == 0 (vòng lặp 0 lần) | state=ACCEPTED, sorted_speakers=[] | send_state_mail(submission) | Gọi mail_template_by_role, 0 lần gọi render_template_to_mail và save_draft | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-07` | Cận biên | len(submission.sorted_speakers) == 1 (0 + 1, vòng lặp 1 lần) | state=ACCEPTED, sorted_speakers=[spk1(user_id=1)] | send_state_mail(submission) | Gọi render_template_to_mail và save_draft đúng 1 lần cho spk1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-096-BB-08` | Cận biên | len(submission.sorted_speakers) == 2 (1 + 1, vòng lặp 2 lần) | state=ACCEPTED, sorted_speakers=[spk1(user_id=1), spk2(user_id=2)] | send_state_mail(submission) | Gọi render_template_to_mail và save_draft đúng 2 lần cho spk1, spk2 | Đúng như kết quả mong đợi | **Pass** |
