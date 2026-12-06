# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-330` (`AccessCodeView.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `AccessCodeView.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-330 `AccessCodeView.get_context_data`
`orga/views/cfp.py:766-774` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | self | str | `detail`; `update`; khác |
| bài dùng mã | DB | QuerySet | có bài nháp / không nháp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `detail` / `update` | Ngữ cảnh có `submissions` = bài dùng mã, trừ bài nháp, kèm diễn giả đã sắp |
| Khác | Ngữ cảnh lớp cha |
