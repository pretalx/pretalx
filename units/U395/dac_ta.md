### U395 `_locale_choices`
`submission/interfaces/filters.py:406-411` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ngôn ngữ nội dung của sự kiện | DB | list | rỗng; có |
| số bài theo ngôn ngữ trong phạm vi | DB | dict | có / không có bài ở ngôn ngữ đó |

**Output**: list `FilterChoice`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Mỗi ngôn ngữ nội dung một lựa chọn `(mã, tên, số bài)`; không có bài thì 0 |
