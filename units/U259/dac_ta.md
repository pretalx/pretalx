### U259 `TalkSlotOrgaSerializer.validate_description`
`api/serializers/schedule.py:136-141` · phương thức (validator) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | mô tả mới |
| `self.instance` | self | `TalkSlot` hoặc `None` | `None` (đang tạo mới); slot chưa gắn bài; slot đã gắn bài |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đang sửa slot đã gắn bài | `ValidationError` "Description can only be edited if there is no submission associated with the slot. …" |
| Còn lại | Trả về `value` |
