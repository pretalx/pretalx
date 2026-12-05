### U095 `_scan_markdown_state`
`mail/domain/preview.py:27-41` · hàm · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str | rỗng; có `` ` ``, `](`, `)`, xuống dòng |
| `state` | tham số | trạng thái | văn bản; trong mã; trong đích liên kết |

**Output**: trạng thái sau khi đọc hết `text`

| Điều kiện | Kết quả |
|---|---|
| `text` rỗng | `state` ban đầu |
| Gặp xuống dòng | Về trạng thái văn bản |
| Trong mã, gặp `` ` `` | Về văn bản |
| Trong đích liên kết, gặp `)` | Về văn bản |
| Ở văn bản, gặp `` ` `` | Vào trạng thái mã |
| Ở văn bản, gặp `(` ngay sau `]` | Vào trạng thái đích liên kết |
| Ký tự khác | Giữ trạng thái |
