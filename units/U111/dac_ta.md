### U111 `SubmissionInfoForm._prefill_initial`
`submission/interfaces/forms/submission.py:78-94` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `initial` | tham số | dict | có / không có `submission_type` |
| `instance` | tham số | `Submission` hoặc `None` | `None`; có (có / không có loại bài, ngôn ngữ) |
| `self.access_code` | self | mã hoặc `None` | `None`; có (có / không có loại bài, track) |

**Output**: `None`; `initial` được bổ sung

| Điều kiện | Kết quả |
|---|---|
| Không có bài hoặc bài chưa có loại | `submission_type` = loại đầu của mã, không thì giá trị sẵn có, không thì loại mặc định của CfP |
| Không có bài và có mã | `track` = track đầu của mã (có thể `None`) |
| Không có bài hoặc bài chưa có ngôn ngữ | `content_locale` = ngôn ngữ sự kiện |
