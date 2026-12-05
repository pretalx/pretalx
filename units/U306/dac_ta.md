### U306 `SubmitterAccessCodeForm.__init__`
`submission/interfaces/forms/access_code.py:17-30` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | kwargs | mã hoặc `None` | không có (mã mới); có |
| `event` | tham số | `Event` | có / không có track hoạt động |

**Output**: form

| Điều kiện | Kết quả |
|---|---|
| Mã mới | Giá trị đầu của `code` là mã ngẫu nhiên |
| Luôn luôn | `submission_types` chỉ chọn trong sự kiện |
| Có track hoạt động | `tracks` chỉ chọn trong sự kiện |
| Không | Không có trường `tracks` |
