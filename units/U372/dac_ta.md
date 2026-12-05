### U372 `EventReviewSettings.scores_formset`
`orga/views/event.py:421-439` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phương thức request | request | str | `POST`; khác |
| hạng mục điểm của sự kiện | DB | QuerySet | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Formset hạng mục điểm của sự kiện (cho xóa, không có dòng trống thêm, tiền tố `scores`) |
| POST | Gắn dữ liệu POST |
| Khác | Không gắn dữ liệu |
