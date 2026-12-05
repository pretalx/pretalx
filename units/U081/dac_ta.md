### U081 `_serialize_changes`
`schedule/domain/changes.py:16-60` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `changes` | tham số | dict `count`, `action`, `new_talks`, `canceled_talks`, `moved_talks` | danh sách rỗng / có |
| bài của slot mới / hủy | changes | — | có; `None` |
| mỗi mục đổi: bài, giờ cũ / mới, phòng cũ / mới, slot mới | changes | — | có; `None` (từng trường) |

**Output**: dict JSON được

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Giữ `count`, `action` |
| Slot mới / hủy | `{id, submission_code}` (mã bài hoặc `None`) |
| Mục đổi | `{submission_code, old_start, new_start (ISO hoặc None), old_room, new_room (pk hoặc None), new_info, new_slot_id (hoặc None)}` |
