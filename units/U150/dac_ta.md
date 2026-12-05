### U150 `PretalxCeleryExceptionReporter.get_extra_intro`
`common/exceptions.py:89-99` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.celery_args` | self | bộ giá trị hoặc rỗng | rỗng; không đủ hai phần tử; đúng hai phần tử (`args`, `kwargs`) |
| `args` | self | iterable hoặc giá trị đơn | rỗng; có phần tử |
| `kwargs` | self | dict | rỗng; có khóa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `celery_args` rỗng hoặc không đúng hai phần tử | `""` |
| `args` khác rỗng | Thêm dòng `"\nTask args: <các phần tử nối bằng ', '>"` |
| `kwargs` khác rỗng | Thêm dòng `"\nTask kwargs: <kwargs>"` |
| Cả hai rỗng | `""` |

**Tùy chọn**
- Ghi chú: `args` là chuỗi sẽ bị nối từng ký tự; `args` chứa phần tử không phải chuỗi gây `TypeError`.
