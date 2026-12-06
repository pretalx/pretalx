# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-263` (`ObjectTypeFilter.get_choices`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/log.py`

Dưới đây là đặc tả Input / Output của unit `ObjectTypeFilter.get_choices` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-263 `ObjectTypeFilter.get_choices`
`common/tables/log.py:22-36` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | thuộc tính `self` | Event \| None | `None` (falsy); đối tượng `event` hợp lệ (không có ActivityLog / có 1 hoặc nhiều `ContentType`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.event` là `None` (falsy) | Trả về `[]` (không truy vấn ORM) |
| `self.event` hợp lệ, không có `ContentType` tương ứng | Trả về `[]` |
| `self.event` hợp lệ, có ≥ 1 `ContentType` | Trả về danh sách `FilterChoice(value=str(ct.id), label=content_type_label(ct))` được sắp xếp tăng dần theo `str(choice.label)` |
