### U385 `User.get_initials`
`person/models/user.py:204-205` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên hiển thị | self | str | rỗng; 1 từ; 2 từ; ≥ 3 từ |

**Output**: str in hoa

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `""` |
| Còn lại | Ký tự đầu của tối đa 2 từ đầu, in hoa |
