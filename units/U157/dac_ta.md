### U157 `task_cleanup_file`
`common/tasks.py:54-88` · hàm (tác vụ nền) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `model` | tham số | str | `Answer`, `Cachedfile`, `Event`, `Profilepicture`, `Resource`, `Speakerinformation`, `Submission`, `User`; tên khác |
| `pk`, `field` | tham số | — | bản ghi còn / đã xóa |
| `path` | tham số | str | trùng file bản ghi đang dùng; khác; file còn / không còn trên đĩa |
| xóa file | môi trường | — | thành công; `OSError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `model` không trong danh sách | Không làm gì |
| Bản ghi còn và trường file vẫn trỏ tới `path` | Không xóa |
| File tại `path` không còn | Không làm gì |
| Còn lại | Xóa file khỏi kho lưu trữ |
| Xóa lỗi | Ghi log "Deleting file … failed.", không ném lỗi |
