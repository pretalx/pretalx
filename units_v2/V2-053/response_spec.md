# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-053` (`Command.handle`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/management/commands/init.py`

Dưới đây là đặc tả Input / Output của unit `Command.handle` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-053 `Command.handle` (lệnh `init`)
`common/management/commands/init.py:55-128` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `options["interactive"]` | tham số dòng lệnh | bool | tương tác; không tương tác |
| biến môi trường `DJANGO_SUPERUSER_EMAIL` và biến tên, slug tổ chức | môi trường | str | đủ; thiếu ít nhất một (chỉ xét khi không tương tác) |
| tên, slug tổ chức | bàn phím hoặc biến môi trường | str | hợp lệ; slug không hợp lệ hoặc đã tồn tại |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tương tác và thiếu biến môi trường | In lỗi "You must provide the environment variable …"; thoát với mã -1 |
| Luôn luôn (nếu không thoát) | Tạo tài khoản quản trị qua `createsuperuser` |
| Slug hợp lệ | Tạo tổ chức và nhóm, quản trị viên vừa tạo là thành viên; in URL tạo sự kiện và URL quản lý nhóm |
| Slug không hợp lệ, chế độ tương tác | In lỗi, hỏi lại slug |
| Slug không hợp lệ, không tương tác | In lỗi; thoát với mã -1 |

**Tùy chọn**
- Toàn bộ chạy trong một transaction.
- Ghi chú: danh sách biến bắt buộc ghi `DJANGO_SUPERUSER_EMAIL` hai lần.
