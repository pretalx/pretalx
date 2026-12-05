### U228 `AvailabilitiesField._parse_availabilities_json`
`common/forms/fields.py:574-598` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `jsonavailabilities` | tham số | str | JSON không hợp lệ; JSON gốc không phải object; object không có `availabilities` hoặc `availabilities` không phải mảng; object có `availabilities` là mảng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không phải JSON hợp lệ | `ValidationError` mã `invalid_json` |
| Gốc không phải object | `ValidationError` mã `invalid_format` ("Should be object, but is …") |
| `availabilities` thiếu hoặc không phải mảng | `ValidationError` mã `invalid_format` ("`availabilities` should be a list, but is …") |
| Hợp lệ | Danh sách `availabilities` (có thể rỗng) |
