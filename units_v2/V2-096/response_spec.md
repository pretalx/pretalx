# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-096` (`send_state_mail`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/submission.py`

Dưới đây là đặc tả Input / Output của unit `send_state_mail` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-096 `send_state_mail`
`submission/domain/submission.py:383-404` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission.state` | thuộc tính tham số `submission` | SubmissionStates | `SubmissionStates.ACCEPTED`, `SubmissionStates.REJECTED`, trạng thái khác (vd. `SUBMITTED`, `CONFIRMED`, `WITHDRAWN`) |
| `submission.sorted_speakers` | thuộc tính tham số `submission` | list[SpeakerProfile] | 0 diễn giả; 1 diễn giả; ≥2 diễn giả |
| `speaker.user_id` | thuộc tính từng phần tử trong `sorted_speakers` | int \| None | `None` / falsy (diễn giả managed, bị bỏ qua); giá trị `int` hợp lệ (diễn giả có tài khoản) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `submission.state` khác `ACCEPTED` và `REJECTED` | Kết thúc ngay (`None`), không tra cứu template và không tạo mail nháp |
| `submission.state` là `ACCEPTED` | Lấy template với `MailTemplateRoles.SUBMISSION_ACCEPT`, duyệt `sorted_speakers`: bỏ qua diễn giả có `user_id` falsy; với diễn giả có `user_id`, gọi `render_template_to_mail(...)` và `save_draft(mail, to_speakers=[speaker], submissions=[submission])` |
| `submission.state` là `REJECTED` | Tương tự trên nhưng lấy template với `MailTemplateRoles.SUBMISSION_REJECT` |
