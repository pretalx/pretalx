# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-059` (`render_diff`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/text/diff.py`

Dưới đây là đặc tả Input / Output của unit `render_diff` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-059 `render_diff`
`common/text/diff.py:88-155` · hàm · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `old_value`, `new_value` | tham số | bất kỳ | `None`; `""`; chuỗi (có / không có Markdown); không phải chuỗi (số, list, …) |
| `threshold` | tham số | int hoặc `None` | `None`; cả hai chuỗi ngắn hơn ngưỡng; ít nhất một chuỗi dài bằng / hơn ngưỡng |
| `markdown` | tham số | bool | True; False |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Hai giá trị đều là chuỗi khác rỗng và (không có ngưỡng hoặc một chuỗi đạt ngưỡng) | `is_diff` = True; `old_html` có các đoạn bị xóa bọc `<del>`, `new_html` có các đoạn thêm bọc `<ins>`, đoạn chung được escape (so khác biệt theo từ) |
| — `markdown` và một trong hai chuỗi có Markdown | Hai HTML trên được render Markdown |
| Còn lại | `is_diff` = False |
| — `markdown` = False | Chỉ có `is_diff` |
| — `markdown` = True | Thêm `old_html` / `new_html` (Markdown đã render) cho bên nào có Markdown |
