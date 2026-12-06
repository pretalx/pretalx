# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-143` (`check_admin_email`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/checks.py`

Dưới đây là đặc tả Input / Output của unit `check_admin_email` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-143 `check_admin_email`
`common/checks.py:102-115` · hàm (Django system check) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list hoặc `None` | rỗng (kiểm tra toàn hệ thống); có giá trị |
| `settings.ADMINS` | môi trường | list | rỗng; có địa chỉ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `app_configs` có giá trị | `[]` |
| `ADMINS` rỗng | Một thông báo mức INFO, mã `pretalx.I002`: "You have not admin contact address configured …" |
| Còn lại | `[]` |
