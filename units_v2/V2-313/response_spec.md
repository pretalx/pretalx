# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-313` (`OutboxMailTable.value_to_recipients`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/mail.py`

Dưới đây là đặc tả Input / Output của unit `OutboxMailTable.value_to_recipients` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-313 `OutboxMailTable.value_to_recipients`
`orga/tables/mail.py:169-175` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.to_speakers.all()` | tham số `record` | `list[Speaker]` | rỗng (`[]`); có 1 speaker; có ≥ 2 speakers (mỗi speaker có `get_display_name()`) |
| `record.to` | tham số `record` | `str \| None` | rỗng (`""`, `None`); chuỗi địa chỉ email không rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `record.to` là falsy (`""` hoặc `None`) | Trả về list `[speaker.get_display_name() for speaker in record.to_speakers.all()]` |
| `record.to` là chuỗi không rỗng (truthy) | Trả về list tên hiển thị của các speaker trong `to_speakers.all()` kèm thêm `record.to` ở cuối |
