# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-029` (`i18n_string`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/flow/utils.py`

Dưới đây là đặc tả Input / Output của unit `i18n_string` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-029 `i18n_string`
`cfp/flow/utils.py:43-67` · hàm · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | `LazyI18nString` / `Promise` / `str` / `dict` / kiểu khác (`None`, `int`, ...) | `LazyI18nString` (trả lại nguyên bản); `Promise` (chuyển sang `str` trong ngữ cảnh `"en"`); `str` (gói thành `{"en": data}`); `dict` (bản đồ locale→chuỗi); kiểu khác (chuẩn hóa thành `{"en": ""}`) |
| `locales` | tham số | Iterable[str] | rỗng hoặc danh sách mã ngôn ngữ (vd. `["en", "de", "fr"]`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `isinstance(data, LazyI18nString)` | Trả về chính đối tượng `data` (không sửa đổi) |
| `data` là `Promise` hoặc `str` | Chuyển thành `dict` `{"en": <str>}`, điền các locale khác `"en"` trong `locales` bằng `gettext(english)` trong ngữ cảnh `language(locale)`, trả về `LazyI18nString(data)` |
| `data` là `dict` | Sao chép sâu `data` (không làm thay đổi dict gốc); với mỗi `locale` trong `locales` nếu `locale != "en"` và `not data.get(locale)` thì điền `gettext(data.get("en", ""))`; trả về `LazyI18nString(data)` |
| `data` thuộc kiểu khác (vd. `None`, `int`) | Chuẩn hóa thành `{"en": ""}`, điền các locale thiếu bằng `gettext("")`, trả về `LazyI18nString(data)` |
