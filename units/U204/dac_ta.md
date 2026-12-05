### U204 `I18nLabelMixin.id_for_label`
`common/forms/widgets.py:230-241` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `id_` | tham số | str hoặc rỗng | rỗng; có giá trị |
| `self.locales` | self | list ngôn ngữ | — |
| `self.enabled_locales` | self | tập ngôn ngữ đang bật | không ngôn ngữ nào trong `locales` được bật; có ít nhất một |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `id_` rỗng | `""` |
| Không ngôn ngữ nào trong `locales` đang bật | `""` |
| Còn lại | `"<id_>_<i>"`, với `i` là vị trí (tính từ 0) của ngôn ngữ đầu tiên đang bật trong `locales` |
