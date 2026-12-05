### U092 `PretalxTable._merge_ordering`
`common/tables/table.py:518-528` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `new_ordering` | tham số | list hoặc `None` | `None` / rỗng; 1 mức; ≥ 2 mức; có phần tử rỗng |
| `saved_ordering` | tham số | list hoặc `None` | `None` / rỗng; 1 mức; ≥ 2 mức; có phần tử rỗng |

**Output**: list (phần tử rỗng đã bị bỏ)

| Điều kiện | Kết quả |
|---|---|
| Một trong hai rỗng | `new_ordering` đã lọc |
| Mới có ≥ 2 mức, hoặc đã lưu chỉ có 1 mức | `new_ordering`, tối đa `MAX_SORT_LEVELS` mức |
| Mới có 1 mức, đã lưu có ≥ 2 mức | `[mức mới, các mức đã lưu từ mức thứ 2]`, tối đa `MAX_SORT_LEVELS` mức |
