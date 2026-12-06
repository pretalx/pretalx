# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-105` (`get_language_scores`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/management/commands/update_translation_percentages.py`

Dưới đây là đặc tả Input / Output của unit `get_language_scores` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-105 `get_language_scores`
`common/management/commands/update_translation_percentages.py:14-37` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `settings.LOCALE_PATHS[0]` | cấu hình Django | Path | thư mục chứa `django.pot` và các file bản dịch |
| `django.pot` (qua `polib.pofile`) | file nguồn | iterable of entries | tập mục `(entry.msgid, entry.msgctxt)` với `total = len(pot_ids) >= 0` |
| `settings.LANGUAGES_INFORMATION` | cấu hình Django | dict | rỗng `{}` hoặc chứa `"en"` và/hoặc các mã ngôn ngữ khác |
| `gettext_module.find(...)` | phụ thuộc gettext | str \| None | `None` (không tìm thấy file `.mo`) hoặc đường dẫn tới file `.mo` |
| `po.translated_entries()` | file `.po` tương ứng | list of entries | 0 đến nhiều mục đã dịch (có thể khớp hoặc không khớp `pot_ids`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `LANGUAGES_INFORMATION` rỗng | Trả về `{}` |
| `lang_code == "en"` | `percentages["en"] = 100` |
| `lang_code != "en"` và không tìm thấy `.mo` (`mo_path` falsy) | `percentages[lang_code] = 0` |
| `lang_code != "en"`, tìm thấy `.mo`, `total > 0` | Đếm số entry trong `po.translated_entries()` có `(msgid, msgctxt) in pot_ids`, gán `percentages[lang_code] = round(translated / total * 100)` |
| `lang_code != "en"`, tìm thấy `.mo`, `total == 0` | Phát sinh `ZeroDivisionError` |
