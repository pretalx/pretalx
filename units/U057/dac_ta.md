### U057 `_handle_submission_move`
`schedule/domain/changes.py:246-286` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | — |
| `old_slots`, `new_slots` | tham số | dict slot | số slot của bài (sau khi bỏ các slot trùng phòng + giờ): cũ > mới; cũ = mới; cũ < mới |

**Output**: `(new, canceled, moved)`

| Điều kiện | Kết quả |
|---|---|
| Slot trùng (phòng, giờ) ở hai bên | Không xuất hiện ở đâu |
| Cũ nhiều hơn mới | Phần dư (đầu danh sách cũ) vào `canceled` |
| Mới nhiều hơn cũ | Phần dư (đầu danh sách mới) vào `new` |
| Các cặp còn lại | Vào `moved`: `{submission, old_start, new_start, old_room, new_room, new_info (thông tin diễn giả của phòng mới), new_slot}` |
