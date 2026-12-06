# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-293` (`BaseEventExtraLinkFormSet.save_new`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/interfaces/forms/event.py`

Dưới đây là đặc tả Input / Output của unit `BaseEventExtraLinkFormSet.save_new` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-293 `BaseEventExtraLinkFormSet.save_new`
`event/interfaces/forms/event.py:429-434` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form liên kết | — |
| `commit` | tham số | bool | True; False |
| `self.role` | self | str | vai trò của formset |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Trả đối tượng liên kết mới có `role` = vai trò của formset |
| `commit` = True | Đối tượng được lưu |
| False | Chưa lưu |
