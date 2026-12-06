# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-115` (`assert_rendered`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/render.py`

Dưới đây là đặc tả Input / Output của unit `assert_rendered` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-115 `assert_rendered`
`mail/domain/render.py:24-42` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `subject`, `text` | tham số | chuỗi | `FormattedString`; `SafeString`; kiểu khác (kể cả `None`, str thường) |
| `text_html` | tham số | chuỗi hoặc `None` | `None`; `FormattedString` / `SafeString`; kiểu khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `subject` hoặc `text` sai kiểu | `TypeError` "Mail <tên> must be a FormattedString or SafeString, got <kiểu>." |
| `text_html` sai kiểu (khác `None`) | `TypeError` "Mail text_html must be a FormattedString or SafeString or None, got <kiểu>." |
| Còn lại | Không lỗi |
