### U193 `get_client_ip`
`person/interfaces/forms/auth.py:41-58` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `TRUSTED_PROXY_COUNT` (`count`) | settings | int | 0; ≥ 1 |
| `X-Forwarded-For` | header | str | thiếu / rỗng; số mục khác rỗng < `count`; = `count`; > `count` |
| `REMOTE_ADDR` | request | str hoặc `None` | — |

**Output**: str hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| `count` > 0, có header, số mục ≥ `count` | Mục thứ `count` tính từ phải (đã bỏ khoảng trắng) |
| Còn lại | `REMOTE_ADDR` |
