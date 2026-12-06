### V2-253 `drop_sensitive_keys`
`common/models/mixins.py:29-36` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | bất kỳ | không phải dict (kể cả list); dict rỗng; dict có khóa nhạy cảm (theo `is_sensitive_key`); dict lồng nhau |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không phải dict | Trả nguyên `data` (list không được lọc bên trong) |
| Dict | Dict mới bỏ mọi khóa nhạy cảm; giá trị là dict được lọc đệ quy |
