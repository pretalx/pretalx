### U253 `Availability.union`
`schedule/models/availability.py:143-161` · classmethod · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `availabilities` | tham số | iterable `Availability` | rỗng; 1 khoảng; nhiều khoảng (chồng / chạm / tách rời) |

**Output**: list `Availability` sắp theo giờ bắt đầu

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `[]` |
| Còn lại | Các khoảng chồng nhau được gộp; khoảng tách rời giữ riêng |
