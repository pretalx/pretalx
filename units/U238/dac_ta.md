### U238 `CRUDView.get_success_url`
`common/views/generic.py:455-460` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.next_url` | self (request) | str hoặc rỗng | có; rỗng |
| `self.action` | self | str | `delete`; khác |
| `self.detail_is_update` | self | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `next_url` | `next_url` |
| `delete`, hoặc `detail_is_update` | URL trang danh sách |
| Còn lại | URL trang chi tiết của đối tượng |
