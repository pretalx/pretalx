### U042 `CfPEditorMixin._build_field_data`
`orga/views/cfp.py:975-1026` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `key` | tham số | str | — |
| cài đặt trường trong CfP | DB | dict | có; không (dùng mặc định); `visibility` `do_not_ask` / `optional` / `required` |
| `auto_required` | tham số | tập | chứa / không chứa `key` |
| lý do tự ẩn | self | str hoặc rỗng | — |
| `fields_config` | tham số | list | có nhãn / gợi ý tùy chỉnh (chuỗi hoặc dict ngôn ngữ); không |
| `form` | tham số | form hoặc `None` | có / không có trường `key` |

**Output**: dict dữ liệu trường hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Không bắt buộc tự động, `do_not_ask`, không có lý do tự ẩn | `None` |
| Bắt buộc tự động | `required` = True |
| `do_not_ask` (có lý do tự ẩn) | `required` = `None` |
| Còn lại | `required` = (`visibility` == `required`) |
| Có nhãn tùy chỉnh | `label` = nhãn tùy chỉnh; trường form (nếu có) nhận nhãn đó |
| Không | `label` = U248 |
| Có gợi ý tùy chỉnh và có trường form | Trường form nhận gợi ý đã render |
| Luôn luôn | Dict có `key`, `help_text`, `min_length`, `max_length`, `max`, `is_question` = False, `form_field`, `default_value`, `auto_hidden_reason`, `is_auto_required` |
