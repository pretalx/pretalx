### U151 `JsonSubfieldMixin.__init__`
`common/forms/mixins.py:42-56` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số (từ khóa) | đối tượng model hoặc không có | có; không |
| `self.instance` | self | đối tượng hoặc rỗng | đã có; chưa có |
| `self.obj` | self | đối tượng hoặc không có | có; không |
| `Meta.json_fields` | self | dict tên trường → tên trường JSON | — |
| dữ liệu trong trường JSON | DB | dict hoặc rỗng | có khóa của trường con; không có |

**Output** (trạng thái của form)

| Điều kiện | Kết quả |
|---|---|
| Form chưa có `instance` và có `obj` | `instance` = `obj` |
| Form chưa có `instance`, không có `obj`, có `self.obj` | `instance` = `self.obj` |
| Dữ liệu JSON có khóa của trường con | Giá trị khởi tạo của trường con = giá trị trong JSON |
| Không có khóa | Giá trị khởi tạo = giá trị mặc định của trường JSON trên model (theo khóa đó) |
