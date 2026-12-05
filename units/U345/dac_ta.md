### U345 `CRUDView.get_back_button`
`common/views/generic.py:540-541` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.next_url` | self | str hoặc rỗng | có; rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `next_url` | Nút quay lại trỏ tới `next_url` |
| Rỗng | Nút quay lại trỏ tới trang danh sách |
