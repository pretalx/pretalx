# V2-096 · `send_state_mail` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 383–404)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_096_send_state_mail.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``submission.sorted_speakers``, ``submission.state``, ``speaker.user_id``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``submission.sorted_speakers``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `submission.state` | P1: `SubmissionStates.ACCEPTED` → role `SUBMISSION_ACCEPT`; P2: `SubmissionStates.REJECTED` → role `SUBMISSION_REJECT`; P3: trạng thái khác (vd. `SUBMITTED`, `CONFIRMED`) → thoát sớm, không gửi mail | — | không có biên số – Enum |
| `submission.sorted_speakers` | P1: danh sách rỗng (`[]`); P2: danh sách không rỗng (≥1 diễn giả) | — | số phần tử `sorted_speakers`: `0` (Biên), `1` (Cận biên), `2` (Cận biên) |
| `speaker.user_id` | P1: có `user_id` (truthy) → render và lưu draft; P2: `None` / falsy (managed speaker) → bỏ qua | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-096-BB-01 | `state`: P3 (`SUBMITTED`) | `submission.state=SubmissionStates.SUBMITTED` | `send_state_mail(submission)` | Trả về `None`, không gọi `mail_template_by_role`, `render_template_to_mail`, `save_draft` | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-02 | `state`: P1 (`ACCEPTED`); `sorted_speakers`: P2; `user_id`: P1 | 1 diễn giả có `user_id=10` | `send_state_mail(submission)` | Gọi `mail_template_by_role(event, SUBMISSION_ACCEPT)`, render mail với locale/context đúng và gọi `save_draft` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-03 | `state`: P2 (`REJECTED`); `sorted_speakers`: P2; `user_id`: P1 | 1 diễn giả có `user_id=20` | `send_state_mail(submission)` | Gọi `mail_template_by_role(event, SUBMISSION_REJECT)`, render mail và gọi `save_draft` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-04 | `state`: P1 (`ACCEPTED`); `sorted_speakers`: P2; `user_id`: P2 (`None`) | 1 diễn giả managed (`user_id=None`) | `send_state_mail(submission)` | Gọi `mail_template_by_role`, bỏ qua diễn giả, không gọi `render_template_to_mail` và `save_draft` | Đúng như kết quả mong đợi | Pass |
| V2-096-BB-05 | `state`: P2 (`REJECTED`); `sorted_speakers`: P2; `user_id`: hỗn hợp P1 & P2 | 2 diễn giả: `[spk_managed(user_id=None), spk_real(user_id=5)]` | `send_state_mail(submission)` | Bỏ qua `spk_managed`, chỉ render và gọi `save_draft` 1 lần cho `spk_real` | Đúng như kết quả mong đợi | Pass |
