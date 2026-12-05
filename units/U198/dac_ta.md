### U198 `Submission.active_resources`
`submission/models/submission.py:635-643` · thuộc tính (cached) · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tài nguyên của bài | DB | list | có link; có tệp (tên khác / bằng `"None"`); không có cả hai |

**Output**: list tài nguyên

| Điều kiện | Kết quả |
|---|---|
| Có link, hoặc có tệp tên khác `"None"` | Có trong danh sách |
| Còn lại | Bị loại |
| — Thứ tự | Theo link tăng dần (tài nguyên tệp xem link là `""`, đứng trước) |
