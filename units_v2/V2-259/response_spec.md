# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-259` (`JSONSerializer.render`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/export.py`

Dưới đây là đặc tả Input / Output của unit `JSONSerializer.render` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-259 `JSONSerializer.render`
`common/tables/export.py:184-202` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table` | tham số | đối tượng có `export_column_names()` và `as_values()` | `as_values()` trả iterator bắt đầu bằng dòng tiêu đề + 0, 1 hoặc nhiều dòng dữ liệu; iterator rỗng (không có header); dòng có số phần tử không khớp `export_column_names()` |
| `file` | tham số | binary file-like (`io.BytesIO`, ...) | luồng ghi nhị phân hợp lệ để `text_writer(file)` bọc UTF-8 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Chỉ có dòng tiêu đề (0 dòng dữ liệu) | Ghi `"[]"` vào `file` |
| Có 1 dòng dữ liệu khớp số cột | Ghi mảng JSON 1 phần tử được format đẹp (`[\n  {\n    ...\n  }\n]`) với từng giá trị đi qua `self.format_value` |
| Có từ 2 dòng dữ liệu trở lên khớp số cột | Ghi mảng JSON nhiều phần tử ngăn cách bằng `,\n` |
| Dòng dữ liệu không khớp độ dài `names` | Ném `ValueError` (từ `zip(..., strict=True)`) |
| `as_values()` rỗng (không có header) | Ném `StopIteration` (từ `next(rows)`) |
