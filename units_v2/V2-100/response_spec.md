# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-100` (`get_option_count_help_text`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/validators/question.py`

Dưới đây là đặc tả Input / Output của unit `get_option_count_help_text` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-100 `get_option_count_help_text`
`submission/validators/question.py:11-28` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str | rỗng; có |
| `min_number`, `max_number` | tham số | int hoặc `None` | `None` / 0; ≥ 1; min = max; min ≠ max |

**Output**: str (đã strip)

| Điều kiện | Kết quả |
|---|---|
| Không có min lẫn max | `text` nguyên vẹn |
| Có cả hai, bằng nhau | "<text> Please select exactly <n> options." |
| Có cả hai, khác nhau | "<text> Please select between <min> and <max> options." |
| Chỉ min | "<text> Please select at least <min> options." |
| Chỉ max | "<text> Please select at most <max> options." |
