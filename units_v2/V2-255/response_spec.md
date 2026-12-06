# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-255` (`ColourColumn.render`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/columns.py`

Dưới đây là đặc tả Input / Output của unit `ColourColumn.render` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-255 `ColourColumn.render`
`common/tables/columns.py:138-143` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | Any | đối tượng có thuộc tính `.color` (VD `Track`/`Tag`) hoặc đối tượng không có `.color` (VD `str`) |
| `record` | tham số | object | bản ghi hàng bảng có thuộc tính `.color` (được đọc khi `value` không có `.color`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `hasattr(value, "color")` là `True` | Gọi `color_dot(color=value.color, label=str(value))` và trả về kết quả |
| `hasattr(value, "color")` là `False` và `record` có `.color` | Gọi `color_dot(color=record.color, label=value)` và trả về kết quả |
| `hasattr(value, "color")` là `False` và `record` không có `.color` | Phát sinh `AttributeError` |
