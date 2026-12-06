# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-006` (`WriteSessionMailForm.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/interfaces/forms/compose.py`

Dưới đây là đặc tả Input / Output của unit `WriteSessionMailForm.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-006 `WriteSessionMailForm.clean`
`mail/interfaces/forms/compose.py:169-248` · phương thức · V(G) 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bộ lọc bài | form | — | có; không |
| `submissions` (mã bài chọn thêm) | form | list | rỗng; có |
| `speakers` (diễn giả chọn thêm) | form | list | rỗng; có |
| lịch hiện tại | DB | `Schedule` hoặc rỗng | có (bài có / không có slot hiển thị); không |
| `managed_recipients` | form | str | `exclude`; `only`; khác |
| email của diễn giả | DB | — | có; không |

**Output**: dữ liệu đã làm sạch, kèm các danh sách trên form

| Điều kiện | Kết quả |
|---|---|
| Không bộ lọc, không bài, không diễn giả | `ValidationError` "Please select at least one filter or specific proposals/speakers as recipients." |
| Bài (lọc ∪ chọn thêm) có slot hiển thị trong lịch hiện tại | Mỗi slot × mỗi diễn giả là một người nhận `{submission, slot, speaker}` |
| Bài không có slot | Mỗi diễn giả là một người nhận `{submission, speaker}` |
| Diễn giả chọn thêm | Mỗi người một mục `{speaker}` |
| `exclude` | Chỉ giữ diễn giả có tài khoản |
| `only` | Chỉ giữ diễn giả không có tài khoản |
| Diễn giả không có email | Vào `unreachable_recipients` (mỗi người một lần) |
| Luôn luôn | Tính thêm cảnh báo placeholder cần bài và placeholder liên kết tài khoản |
