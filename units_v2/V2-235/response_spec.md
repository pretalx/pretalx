# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-235` (`check_postgres_version_deploy`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/checks.py`

Dưới đây là đặc tả Input / Output của unit `check_postgres_version_deploy` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-235 `check_postgres_version_deploy`
`common/checks.py:219-222` · hàm (`@register(deploy=True)`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | `list[AppConfig] \| None` | `None` hoặc danh sách rỗng `[]` (chạy kiểm tra toàn hệ thống); danh sách không rỗng (chỉ định app cụ thể) |
| `**kwargs` | tham số | dict | các tham số mở rộng từ khung Django system checks (không sử dụng trực tiếp) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `app_configs` truthy (danh sách không rỗng) | Trả về `[]` (không gọi `_postgres_version_messages()`) |
| `app_configs` falsy (`None` hoặc `[]`) | Gọi và trả về kết quả từ `_postgres_version_messages()` |
