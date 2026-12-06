# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-391` (`Submission.get_content_locale_display`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/submission.py`

Dưới đây là đặc tả Input / Output của unit `Submission.get_content_locale_display` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-391 `Submission.get_content_locale_display`
`submission/models/submission.py:487-491` · phương thức · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.content_locale` | thuộc tính `self` | `str` | mã ngôn ngữ nằm trong `named_content_locales`; chỉ nằm trong `available_content_locales`; không nằm trong cả hai |
| `self.event.named_content_locales` | thuộc tính `self` | `Iterable[tuple[str, Any]]` | danh sách cặp `(mã, tên hiển thị)` của các ngôn ngữ đã bật trong sự kiện |
| `self.event.available_content_locales` | thuộc tính `self` | `Iterable[tuple[str, Any]]` | danh sách cặp `(mã, tên hiển thị)` của tất cả ngôn ngữ khả dụng |

**Output**: `str`

| Điều kiện | Kết quả |
|---|---|
| `self.content_locale` có trong `event.named_content_locales` | Trả về `str(tên hiển thị)` từ `named_content_locales` |
| `self.content_locale` không có trong `named_content_locales` nhưng có trong `available_content_locales` | Trả về `str(tên hiển thị)` từ `available_content_locales` |
| `self.content_locale` không có trong cả hai danh sách | Trả về `str(self.content_locale)` |
