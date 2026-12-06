# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-111` (`Event.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/models/event.py`

Dưới đây là đặc tả Input / Output của unit `Event.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-111 `Event.clean`
`event/models/event.py:465-481` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `slug` | self | str | rỗng; có chữ hoa; trùng sự kiện khác; duy nhất |
| `date_from`, `date_to` | self | `date` hoặc rỗng | thiếu một; `from` ≤ `to`; `from` > `to` |
| `locale`, `locales` | self | str, list | thiếu; `locale` thuộc `locales`; không thuộc |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có slug | Slug chuyển thành chữ thường |
| Slug trùng sự kiện khác | Lỗi kiểm tra slug |
| `date_from` > `date_to` | `ValidationError` ở `date_from` |
| `locale` không thuộc `locales` | `ValidationError` ở `locale` "Your default language needs to be one of your active languages." |
| Còn lại | Không lỗi |
