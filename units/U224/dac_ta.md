### U224 `is_agenda_visible`
`agenda/rules.py:38-46` · hàm (predicate quyền) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` hoặc `None` | không được dùng |
| `event` | tham số | đối tượng có thuộc tính `event` | `event.event` rỗng; có sự kiện |
| `event.is_public` | DB | bool | True; False |
| cờ `show_schedule` | cấu hình | bool | True; False |
| `event.current_schedule` | DB | `Schedule` hoặc `None` | có lịch đã phát hành; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.event` rỗng | `False` |
| Sự kiện không công khai | `False` |
| Cờ `show_schedule` tắt | `False` |
| Chưa có lịch phát hành | `False` |
| Còn lại (công khai, bật cờ, có lịch) | `True` |

**Tùy chọn**
- Mục đích: quyết định trang lịch công khai có được hiển thị không.
- Ghi chú: cả bốn điều kiện nằm trong một biểu thức `and`, nên coverage.py không ghi nhận nhánh (xem báo cáo C2).
