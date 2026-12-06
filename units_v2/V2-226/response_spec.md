# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-226` (`RequestRequire.get_help_text`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/forms.py`

Dưới đây là đặc tả Input / Output của unit `RequestRequire.get_help_text` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-226 `RequestRequire.get_help_text`
`cfp/forms.py:160-181` · phương thức tĩnh · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | str hoặc `None` | rỗng; có giá trị |
| `min_length` | tham số | int hoặc `None` | rỗng (`None` hoặc 0); ≥ 1 |
| `max_length` | tham số | int hoặc `None` | rỗng (`None` hoặc 0); ≥ 1 |
| `count_in` | tham số | str, mặc định `"chars"` | `"chars"`; `"words"`; giá trị khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `min_length` và `max_length` đều rỗng | Trả về `text` nguyên vẹn (kể cả `None`) |
| Có giới hạn, `count_in` không phải `"chars"`/`"words"` | `KeyError` |
| Có cả min và max | `text` + " " + "Please write between {min} and {max} characters." (hoặc "… words.") |
| Chỉ có min | `text` + " " + "Please write at least {min} characters." (hoặc "… words.") |
| Chỉ có max | `text` + " " + "Please write at most {max} characters." (hoặc "… words.") |
| Có giới hạn, `text` rỗng | Chỉ có câu hướng dẫn, không có khoảng trắng đầu |
