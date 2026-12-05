### U073 `LogMixin.get_instance_data`
`common/models/mixins.py:128-169` · phương thức · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các trường của model | self | — | trường bị loại (`created`, `updated`, `is_active`, `last_login`, `user`, `event`, `code`, tên nhạy cảm, tên chứa `thumbnail`, `auto_now`, `auto_now_add`); khóa ngoại; `FileField`; `UUIDField`; trường khác |
| giá trị mỗi trường | self | — | rỗng; có giá trị |

**Output**: dict tên trường → giá trị

| Điều kiện | Kết quả |
|---|---|
| Trường bị loại | Không có trong dict |
| Khóa ngoại | Giá trị khóa (id), không nạp đối tượng |
| `FileField` | Tên file; `None` nếu không có file |
| `UUIDField` | Chuỗi UUID; `None` nếu rỗng |
| Trường khác | Giá trị đã chuyển sang dạng ghi nhật ký được |

**Tùy chọn**
- Ghi chú: không xét quan hệ nhiều-nhiều.
