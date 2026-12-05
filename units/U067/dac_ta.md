### U067 `SubmissionOrgaForm._configure_attendee_signup_required`
`submission/interfaces/forms/submission.py:419-454` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tính năng `attendee_signup` | DB | bool | tắt; bật |
| trường `attendee_signup_required` | form | — | có; không |
| track / loại bài của bài | DB | — | có / không; có / không yêu cầu đăng ký |
| bài | self | `Submission` | mới; đã lưu với giá trị `True` / `False` / `None` |

**Output**: form đã cấu hình

| Điều kiện | Kết quả |
|---|---|
| Tính năng tắt | Bỏ trường |
| Không có trường | Không đổi |
| Còn lại | Lựa chọn `unknown` "Default (currently: <Requires signup / No signup>)", `true` "Requires signup", `false` "No signup"; mặc định là "Requires signup" khi track hoặc loại bài yêu cầu đăng ký |
| — Bài đã lưu, giá trị `True` | Giá trị đầu `"true"` |
| — Bài đã lưu, giá trị `False` | Giá trị đầu `"false"` |
| — Còn lại | Giá trị đầu `"unknown"` |
