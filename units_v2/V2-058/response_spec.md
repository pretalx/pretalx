# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-058` (`CSVSerializer.format_value`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/export.py`

Dưới đây là đặc tả Input / Output của unit `CSVSerializer.format_value` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-058 `CSVSerializer.format_value`
`common/tables/export.py:136-148` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | `None`; bool; list / tuple / set; `datetime`; `date` / `time`; kiểu khác |
| `self.options["list_delimiter"]` | self | str | khóa có trong bảng dấu phân cách; không có (mặc định xuống dòng) |

**Output**: `str`

| Điều kiện | Kết quả |
|---|---|
| `None` | `""` |
| bool | `"Yes"` / `"No"` (đã dịch) |
| list / tuple / set | Các phần tử định dạng đệ quy, nối bằng dấu phân cách |
| `datetime` | Chuỗi ISO theo múi giờ sự kiện |
| `date` / `time` | Chuỗi ISO |
| Còn lại | `str(value)` |
