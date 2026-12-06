### V2-261 `BooleanFilter.selected_values`
`common/tables/filters.py:395-398` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bool \| None \| Any | `None`; giá trị truthy (`True`, ...); giá trị falsy khác `None` (`False`, `0`, `""`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value is None` | Trả về `[EMPTY_VALUE]` (`["__none__"]`) |
| `value` không phải `None` và truthy | Trả về `["true"]` |
| `value` không phải `None` và falsy | Trả về `["false"]` |
