### V2-243 `I18nMarkdownTextarea.format_output`
`common/forms/widgets.py:277-281` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `rendered_widgets` | tham số | list[str] | danh sách chuỗi HTML widget con: 0 phần tử, 1 phần tử, hoặc ≥ 2 phần tử |
| `id_` | tham số | str | chuỗi thường, chuỗi rỗng, hoặc chuỗi chứa ký tự HTML đặc biệt (`<`, `>`, `"`, `&`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `len(rendered_widgets) <= 1` | `<div class="i18n-form-group i18n-markdown-group i18n-form-single-language" id="{escape(id_)}">{"".join(rendered_widgets)}</div>` |
| `len(rendered_widgets) >= 2` | `<div class="i18n-form-group i18n-markdown-group" id="{escape(id_)}">{"".join(rendered_widgets)}</div>` |
