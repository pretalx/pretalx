### U229 `JsonSubfieldMixin._apply_json_subfields`
`common/forms/mixins.py:58-67` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `Meta.json_fields` | self | dict tên trường → tên trường JSON | — |
| `self.cleaned_data` | self | dict | có / không có trường con |
| trường JSON trên `instance` | self | dict hoặc rỗng | rỗng; có dữ liệu |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trường con không có trong `cleaned_data` | Bỏ qua |
| Trường con có trong `cleaned_data` | Ghi giá trị vào khóa tương ứng của trường JSON trên `instance` (tạo dict mới nếu đang rỗng) |
| Luôn luôn | Trả về tập tên các trường JSON đã bị ghi (rỗng nếu không có) |
