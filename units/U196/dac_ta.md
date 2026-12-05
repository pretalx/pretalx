### U196 `SubmissionInfoForm._configure_submission_types`
`submission/interfaces/forms/submission.py:139-156` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| CfP yêu cầu thời lượng | DB | bool | True; False |
| loại bài bị khóa | self | bool | True; False |
| loại bài được chọn (U083) | — | QuerySet, bool | — |
| trường `duration` | form | — | không có; bắt buộc; không bắt buộc |

**Output**: form đã cấu hình

| Điều kiện | Kết quả |
|---|---|
| CfP yêu cầu thời lượng | Không hiện thời lượng mặc định trong lựa chọn loại bài |
| Loại bài bị khóa | Trường loại bài chỉ có các loại được phép và bị vô hiệu hóa |
| Còn lại | Gắn lựa chọn loại bài (theo giới hạn mã) |
| — Có trường loại bài và trường thời lượng không bắt buộc | Thêm gợi ý thời lượng mặc định vào mô tả trường thời lượng |
