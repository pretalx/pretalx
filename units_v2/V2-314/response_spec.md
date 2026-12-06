# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-314` (`OutboxMailTable.value_template_role`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/mail.py`

Dưới đây là đặc tả Input / Output của unit `OutboxMailTable.value_template_role` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-314 `OutboxMailTable.value_template_role`
`orga/tables/mail.py:197-200` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.template` | tham số `record` | `MailTemplate \| None` | `None`; đối tượng template có thuộc tính `role` |
| `record.template.role` | tham số `record` | `str \| None` | `None` / `""` (falsy); chuỗi role không rỗng (truthy, ví dụ `"new_submission"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `record.template` khác `None` và `record.template.role` không rỗng | Trả về `record.template.role` |
| `record.template` là `None` hoặc `record.template.role` rỗng/`None` | Trả về `None` |
