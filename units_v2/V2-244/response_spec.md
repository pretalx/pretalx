# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-244` (`HtmlDateInput.format_value`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/widgets.py`

Dưới đây là đặc tả Input / Output của unit `HtmlDateInput.format_value` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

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
