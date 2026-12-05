### U286 `SubmissionValuesMixin._anonymisable`
`orga/tables/submission.py:131-134` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.can_view_speakers` | self | bool | True; False |
| `record.is_anonymised` | DB | bool | True; False |
| `attribute` | tham số | str | tên thuộc tính |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không được xem diễn giả và bài đã ẩn danh | Giá trị đã ẩn danh của thuộc tính |
| Còn lại | Giá trị thật của thuộc tính |
