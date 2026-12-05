### U240 `build_session_mail_task_data`
`mail/domain/compose.py:37-51` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template` | tham số | `MailTemplate` | — |
| `recipient_contexts` | tham số | list dict | rỗng; mỗi phần tử có `speaker`, có / không có `submission`, `slot` |
| `skip_queue` | tham số | bool | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{"template_id", "recipients", "skip_queue"}` |
| Mỗi ngữ cảnh | Phần tử `{"speaker_id"}`; thêm `submission_id` / `slot_id` nếu có bài / slot |
