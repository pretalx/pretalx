### U359 `AddSpeakerForm._render_invite`
`orga/forms/submission.py:135-154` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `locale` | tham số | str | — |
| `self.submission` | self | `Submission` hoặc `None` | có; không |
| mẫu thư mời | self | `MailTemplate` | placeholder có / không có dữ liệu |

**Output**: dict `{subject, text}`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tiêu đề và nội dung mẫu đã điền placeholder theo ngôn ngữ `locale`; placeholder thiếu dữ liệu được giữ nguyên, không lỗi |
| Có bài | Ngữ cảnh gồm sự kiện và bài |
| Không có | Ngữ cảnh chỉ gồm sự kiện |
