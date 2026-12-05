### U141 `EventWizardPluginForm.__init__`
`event/interfaces/forms/event.py:701-735` · phương thức (khởi tạo) · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| plugin đã cài theo nhóm | môi trường | dict nhóm → list plugin | rỗng; có |
| `copy_from_event` | tham số | `Event` hoặc `None` | `None`; có (plugin còn / không còn cài) |

**Output** (trường của form)

| Điều kiện | Kết quả |
|---|---|
| Không có plugin | Form không có trường `plugins` |
| Có plugin | Trường `plugins` (không bắt buộc) với lựa chọn nhóm theo danh mục |
| Có sự kiện nguồn | Giá trị đầu = plugin của sự kiện nguồn còn được cài |
| Không có | Giá trị đầu rỗng |
