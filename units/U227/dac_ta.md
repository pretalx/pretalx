### U227 `InfoStep.get_form_initial`
`cfp/flow/steps.py:65-75` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?submission_type=` | request (GET) | str | không có; `"<số>"` hoặc `"<số>-<chữ>"`; không bắt đầu bằng số |
| `?track=` | request (GET) | str | tương tự |
| loại bài, track theo pk | DB | đối tượng hoặc không có | thuộc sự kiện hiện tại; thuộc sự kiện khác; không tồn tại |

**Output** (dict giá trị ban đầu của form, xét riêng từng tham số)

| Điều kiện | Kết quả |
|---|---|
| Tham số không có | Không thêm khóa |
| Phần trước dấu `-` không đổi được sang số nguyên | Không thêm khóa, không báo lỗi |
| Tìm được đối tượng cùng sự kiện có pk đó | Thêm khóa `submission_type` / `track` với đối tượng đó |
| Không tìm được (pk không tồn tại hoặc thuộc sự kiện khác) | Không thêm khóa |
