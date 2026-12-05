### U279 `ActionConfirmMixin.get_context_data`
`common/views/mixins.py:449-458` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action_text`, `action_title`, `action_object_name` | self | giá trị hoặc hàm | là hàm; giá trị thường |
| `action_confirm_color`, `action_confirm_label` | self | str | — |

**Output**: dict ngữ cảnh

| Điều kiện | Kết quả |
|---|---|
| Thuộc tính là hàm | Ngữ cảnh nhận kết quả gọi hàm |
| Thuộc tính là giá trị | Ngữ cảnh nhận giá trị |
| Luôn luôn | `submit_buttons_extra` = [nút quay lại]; `submit_buttons` = [nút có màu và nhãn xác nhận] |
