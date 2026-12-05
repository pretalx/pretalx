### U257 `version_prefix`
`agenda/views/widget.py:65-71` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `version` | tham số | str hoặc `None` | rỗng; có giá trị |
| `request.event.current_schedule` | DB | `Schedule` hoặc `None` | có; `None` |
| `event` | tham số | — | không được dùng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `version` rỗng và có lịch hiện tại | Phiên bản của lịch hiện tại |
| Còn lại | `version` như truyền vào (có thể là `None`) |

**Tùy chọn**
- Mục đích: tạo tiền tố khóa cache, để cache tự hết hiệu lực khi phát hành lịch mới.
