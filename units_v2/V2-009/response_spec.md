# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-009` (`Command.handle`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/management/commands/shell.py`

Dưới đây là đặc tả Input / Output của unit `Command.handle` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-009 `Command.handle` (lệnh `shell`)
`common/management/commands/shell.py:59-141` · phương thức · V(G) 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| chế độ không tương tác | tham số dòng lệnh | bool | có (`-c` hoặc stdin không phải terminal); không |
| `print_sql` | tham số dòng lệnh | bool | bật; tắt |
| `unsafe_disable_scopes` | tham số dòng lệnh | bool | bật; tắt |
| `event` | tham số dòng lệnh | str | không có; slug có thật (không phân biệt hoa thường); slug không có |
| `no_startup` | tham số dòng lệnh | bool | bật; tắt |
| biến `PYTHONSTARTUP` | môi trường | str | đã có; chưa có |
| `interface` | tham số dòng lệnh | str | `bpython`; `python`; khác (dùng IPython nếu cài) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tương tác | Mức chi tiết đặt về 0 |
| `print_sql` bật | Mọi câu SQL được in ra |
| `unsafe_disable_scopes` bật | Mở shell không giới hạn phạm vi sự kiện |
| Không có `event` | In lỗi "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"; thoát -1 |
| Slug không tồn tại | In lỗi "Event not found!"; thoát -1 |
| `no_startup`, hoặc đã có `PYTHONSTARTUP`, hoặc không tương tác | Mở shell trong phạm vi sự kiện, không tạo file khởi động |
| Còn lại | Tạo file khởi động tạm gán biến `event`; in `event` và giá trị theo kiểu IPython hoặc Python; mở shell trong phạm vi sự kiện |
| Sau khi shell kết thúc (kể cả lỗi) | Xóa biến `PYTHONSTARTUP` và file khởi động tạm |
