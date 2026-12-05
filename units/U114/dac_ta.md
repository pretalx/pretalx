### U114 `generic_event_prefetch`
`common/domain/queries/log.py:14-45` · hàm · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các model đã đăng ký | môi trường | danh sách model Django | model có khóa ngoại tên `event` / `submission` / `question` trỏ đúng tới `Event` / `Submission` / `Question`; model không có; model có khóa ngoại `user` trỏ tới `User` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Một `GenericPrefetch("content_object", …)` gồm một queryset cho mỗi model có ít nhất một khóa ngoại đủ điều kiện |
| Model có khóa `event` / `submission` / `question` | Queryset của model nạp kèm cấu hình CfP qua khóa đó |
| Model đủ điều kiện có thêm khóa `user` | Queryset nạp kèm người dùng |
| Model không có khóa đủ điều kiện | Không có trong kết quả, kể cả khi có khóa `user` |

**Tùy chọn**
- Tác dụng phụ: nạp trước content type của các model đủ điều kiện vào cache.
