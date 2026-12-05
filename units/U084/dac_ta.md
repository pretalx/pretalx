### U084 `ReviewScoreCategoryForm.clean`
`submission/interfaces/forms/review.py:196-219` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các trường `value_<id>` | form | số hoặc `None` | `None`; khác nhau; có giá trị trùng |
| nhãn của điểm mới `label_<id>` | form | str | rỗng (điểm bị bỏ qua); có |

**Output**: dữ liệu đã làm sạch

| Điều kiện | Kết quả |
|---|---|
| Có giá trị trùng (không tính `None` và điểm mới không có nhãn) | Lỗi "A score cannot be used twice in the same review category." ở từng trường trùng và lỗi chung |
| Còn lại | Không thêm lỗi |
