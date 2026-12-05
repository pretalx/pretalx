### U074 `XLSXSerializer.format_value`
`common/tables/export.py:226-247` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | list / tuple / set (phần tử bool, `None`, khác); `datetime`; `date` năm < 1900 / ≥ 1900; `time`; `None`; bool, int, float, `Decimal`; kiểu khác |
| `self.options["list_delimiter"]` | self | str | như U135 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| list / tuple / set | Chuỗi nối các phần tử bằng dấu phân cách; phần tử bool → `"Yes"`/`"No"`, `None` → `""`, phần tử khác định dạng đệ quy |
| `datetime` | Đổi sang múi giờ sự kiện trước khi xét tiếp |
| `date` / `datetime` năm < 1900 | Chuỗi ISO |
| `None`, bool, số, `date`, `time` | Giữ nguyên kiểu |
| Còn lại | `str(value)` |
