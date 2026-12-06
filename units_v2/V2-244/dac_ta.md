### V2-244 `HtmlDateInput.format_value`
`common/forms/widgets.py:525-528` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | `datetime.date \| datetime.datetime \| str \| None \| Any` | đối tượng `dt.date`, `dt.datetime`, chuỗi ngày, `None`/falsy, hoặc kiểu khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` truthy và là `dt.date` hoặc `dt.datetime` | Chuỗi định dạng `"YYYY-MM-DD"` (`value.strftime("%Y-%m-%d")`) |
| `value` falsy (`None`, `""`) hoặc không phải `dt.date`/`dt.datetime` | Trả về nguyên `value` |
