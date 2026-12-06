# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-245` (`HtmlDateTimeInput.format_value`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/widgets.py`

Dưới đây là đặc tả Input / Output của unit `HtmlDateTimeInput.format_value` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-245 `HtmlDateTimeInput.format_value`
`common/forms/widgets.py:547-550` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | `datetime.datetime \| datetime.date \| str \| None \| Any` | đối tượng `dt.datetime`, `dt.date` (không phải `datetime`), chuỗi, `None`/falsy, hoặc kiểu khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` truthy và là `dt.datetime` | Chuỗi định dạng `"YYYY-MM-DDTHH:MM"` (`value.strftime("%Y-%m-%dT%H:%M")`) |
| `value` falsy (`None`, `""`) hoặc không phải `dt.datetime` (kể cả `dt.date`) | Trả về nguyên `value` |
