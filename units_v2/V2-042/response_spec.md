# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-042` (`ScheduleView.get`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/schedule.py`

Dưới đây là đặc tả Input / Output của unit `ScheduleView.get` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-042 `ScheduleView.get`
`agenda/views/schedule.py:143-172` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| header `Accept` | request | str | rỗng; `*/*`; có `text/html`; có `text/plain`; có `application/xml` hoặc `text/xml`; có `application/json`; giá trị khác |
| `self.is_html_export` | self | bool | chỉ True khi chạy lệnh xuất HTML |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đang xuất HTML tĩnh | Trang HTML |
| `Accept` rỗng hoặc đúng `*/*` | Lịch dạng văn bản |
| Chấp nhận `text/html` (kể cả qua `*/*` trong danh sách) | Trang HTML |
| Chấp nhận `text/plain` | Lịch dạng văn bản |
| Chấp nhận `application/xml` hoặc `text/xml` | Chuyển hướng 303 tới URL xuất Frab XML |
| Chấp nhận `application/json` | Chuyển hướng 303 tới URL xuất Frab JSON |
| Còn lại | Trang HTML |
