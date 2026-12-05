### U178 `InfoForm.clean_additional_speaker`
`submission/interfaces/forms/submission.py:284-308` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `additional_speaker` | form | list email | rỗng; có |
| bài | self | `Submission` | chưa lưu; đã lưu |
| lời mời sẵn có của bài | DB | list email | email đã mời (so không phân biệt hoa thường) / chưa |
| số diễn giả hiện có, số lời mời chờ | DB | int | — |
| giới hạn diễn giả (U310) | DB | int | tổng ≤ giới hạn; > giới hạn |

**Output**: list email

| Điều kiện | Kết quả |
|---|---|
| Rỗng | Danh sách rỗng |
| Bài chưa lưu | Kiểm tra giới hạn với hiện có = 1, chờ = 0, thêm = số email |
| Bài đã lưu | Kiểm tra giới hạn với hiện có, chờ thực tế, thêm = số email chưa được mời |
| — Không có email mới | Không kiểm tra |
| Vượt giới hạn | `ValidationError` (U310) |
| Còn lại | Danh sách email |
