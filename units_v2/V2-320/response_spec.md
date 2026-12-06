# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-320` (`TableExportTable.count_filters`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/table_export.py`

Dưới đây là đặc tả Input / Output của unit `TableExportTable.count_filters` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-320 `TableExportTable.count_filters`
`orga/tables/table_export.py:76-84` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.filters` | thuộc tính tham số `record` | dict \| None | `None` / `{}` (falsy); dict khác rỗng ánh xạ `param -> values` |
| `record.table_class` | thuộc tính tham số `record` | type \| None | lớp bảng truyền cho `self.get_filter_defaults(record.table_class)` |
| `self.get_filter_defaults` | phương thức `self` | callable | trả về dict ánh xạ `param -> danh sách giá trị mặc định` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `record.filters` rỗng hoặc `None` | Trả về `0` (không gọi `self.get_filter_defaults`) |
| `record.filters` khác rỗng | Trả về số lượng cặp `(param, values)` mà `_as_values(values) != defaults.get(param)` |
