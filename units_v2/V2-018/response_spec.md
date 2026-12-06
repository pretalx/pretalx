# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-018` (`Answer.answer_string`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/question.py`

Dưới đây là đặc tả Input / Output của unit `Answer.answer_string` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-018 `Answer.answer_string`
`submission/models/question.py:532-556` · thuộc tính · V(G) 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| kiểu câu hỏi | DB | str | `number` / `string` / `text` / `url`; `boolean`; `date`; `datetime`; `file`; lựa chọn |
| `answer` | DB | str | rỗng; ISO hợp lệ (có / không múi giờ); không hợp lệ |
| `boolean_answer` | DB | bool hoặc `None` | True; False; `None` |
| tệp | DB | — | có; không |
| lựa chọn đã chọn | DB | list | — |

**Output**: str

| Điều kiện | Kết quả |
|---|---|
| Kiểu văn bản / số / URL | `answer`, rỗng thì `""` |
| `boolean` | "Yes" / "No" / `""` |
| `date` hợp lệ | Ngày định dạng ngắn |
| `datetime` hợp lệ | Ngày giờ ngắn theo múi giờ sự kiện (không có múi giờ thì coi là giờ sự kiện) |
| `date` / `datetime` không hợp lệ | `answer` nguyên bản |
| `file` | URL tệp, không có thì `""` |
| Lựa chọn | Các lựa chọn nối bằng ", " |
