### U221 `ReviewForm.clean`
`submission/interfaces/forms/review.py:328-345` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| điểm mỗi hạng mục `score_<id>` | form | str hoặc `None` | `""`; `"-"`; `None`; điểm cụ thể |
| hạng mục bắt buộc của sự kiện | DB | — | đủ / thiếu điểm |

**Output**: dữ liệu đã làm sạch

| Điều kiện | Kết quả |
|---|---|
| Điểm `"-"` | Đổi thành `""` |
| Thiếu điểm bắt buộc (chỉ tính điểm cụ thể) | Lỗi chung của form |
| Còn lại | Không thêm lỗi |
