### U125 `ReviewScoreCategoryForm.save`
`submission/interfaces/forms/review.py:221-239` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| điểm hiện có | form | list | trường liên quan có / không thay đổi; giá trị rỗng / có |
| điểm mới | form | list | có / không có giá trị; có / không có nhãn |

**Output**: hạng mục đã lưu

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu hạng mục |
| Điểm hiện có thay đổi, giá trị rỗng | Xóa điểm |
| Điểm hiện có thay đổi, có giá trị | Cập nhật giá trị và nhãn |
| Điểm hiện có không đổi | Giữ nguyên |
| Điểm mới có giá trị và nhãn | Tạo điểm |
| Điểm mới thiếu giá trị hoặc nhãn | Không tạo |
