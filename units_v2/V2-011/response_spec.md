# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-011` (`QuestionColumn.value`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/columns.py`

Dưới đây là đặc tả Input / Output của unit `QuestionColumn.value` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-011 `QuestionColumn.value`
`common/tables/columns.py:527-557` · phương thức · V(G) 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| câu trả lời của dòng | DB (qua bảng) | `Answer` hoặc rỗng | không có; có |
| loại câu hỏi | DB | str | `multiple_choice`; `boolean`; `file`; `date`; `datetime`; `number`; loại khác |
| `answer` | DB | str | ISO hợp lệ / không; số hữu hạn; `NaN` / `Infinity`; không phải số |
| file trả lời | DB | file hoặc rỗng | có; không |
| múi giờ sự kiện | DB | tz | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có câu trả lời | `None` |
| `multiple_choice` | List chuỗi các lựa chọn đã chọn |
| `boolean` | Giá trị bool của câu trả lời |
| `file` không có file | `None` |
| `file` có file | URL tuyệt đối = URL gốc của sự kiện + URL file |
| `date` / `datetime` không phải ISO | Chuỗi câu trả lời, hoặc `None` nếu rỗng |
| `date` hợp lệ | Đối tượng `date` |
| `datetime` hợp lệ không có múi giờ | `datetime` gắn múi giờ sự kiện |
| `datetime` hợp lệ có múi giờ | `datetime` giữ nguyên |
| `number` là số hữu hạn | `Decimal` |
| `number` không phải số hoặc vô hạn / NaN, và loại khác | Chuỗi câu trả lời, hoặc `None` nếu rỗng |
