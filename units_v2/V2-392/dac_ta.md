### V2-392 `Submission.integer_uuid`
`submission/models/submission.py:507-529` · thuộc tính (cached) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `code` | DB | str | rỗng; chỉ ký tự trong bảng (bảng mã + `1,2,4,5,6,0`); có ký tự ngoài bảng |

**Output**: int

| Điều kiện | Kết quả |
|---|---|
| Mã rỗng | `0` |
| Có ký tự ngoài bảng | `KeyError` |
| Còn lại | Giá trị của mã đọc như số theo cơ số = độ dài bảng (trái sang phải) |
