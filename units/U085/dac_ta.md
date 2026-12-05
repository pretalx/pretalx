### U085 `widget_data`
`agenda/views/widget.py:74-127` · hàm (view) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.method` | request | str | `OPTIONS`; khác |
| quyền `schedule.view_widget_schedule` | DB | bool | có; không |
| quyền `schedule.orga_view_schedule` | DB | bool | có; không |
| `version` | tham số, hoặc `?v=` | str | rỗng; `"wip"`; phiên bản có thật; phiên bản không có |
| lịch hiện tại của sự kiện | DB | `Schedule` hoặc `None` | có; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Phương thức `OPTIONS` | JSON rỗng `{}`, kèm header CORS |
| Không có quyền xem widget | `Http404` |
| `version` = `"wip"` và không có quyền xem lịch của ban tổ chức | `Http404` |
| `version` = `"wip"` và có quyền | JSON dữ liệu của lịch đang soạn, gồm mọi bài |
| `version` khớp một lịch (không phân biệt hoa thường) | JSON dữ liệu của lịch đó |
| `version` rỗng hoặc không khớp, có lịch hiện tại | JSON dữ liệu của lịch hiện tại |
| Không xác định được lịch nào | `Http404` |
| Mọi phản hồi JSON | Có header `Access-Control-Allow-Origin: *` và `Access-Control-Allow-Headers` |

**Tùy chọn**
- Tác dụng phụ: phản hồi được cache (1 phút phía trình duyệt, 5 phút phía máy chủ) khi lịch công khai và có phiên bản.
