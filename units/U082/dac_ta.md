### U082 `_overlapping_pks`
`schedule/domain/warnings.py:239-261` · generator · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `entries` | tham số | list `(pk, start, end)` | rỗng; có cặp chồng nhau; chỉ chạm mép; tách rời |
| `subset_pks` | tham số | set hoặc `None` | `None`; có |

**Output**: generator pk (hai khoảng chồng khi `start_a < end_b` và `start_b < end_a`)

| Điều kiện | Kết quả |
|---|---|
| `subset_pks` = `None` | Với mỗi cặp chồng nhau: cả hai pk (có thể lặp nếu chồng nhiều cặp) |
| Có `subset_pks` | Mỗi pk trong tập chồng với ít nhất một mục khác: một lần |
| Chỉ chạm mép (`end_a == start_b`) | Không tính là chồng |
