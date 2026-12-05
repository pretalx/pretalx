### U278 `ActionConfirmMixin.action_back_url`
`common/views/mixins.py:434-441` · thuộc tính · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `next` hợp lệ | request | str hoặc rỗng | có; không |
| tham số `back` | request | str hoặc rỗng | có; không |
| đường dẫn hiện tại | request | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có `next` hợp lệ | URL `next` |
| Có `back` | Giá trị `back` |
| Còn lại | Đường dẫn hiện tại bỏ đoạn cuối (lên một cấp) |
