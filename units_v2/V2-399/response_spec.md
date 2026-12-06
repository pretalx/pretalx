# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-399` (`validate_speaker_on_talk`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/validators/feedback.py`

Dưới đây là đặc tả Input / Output của unit `validate_speaker_on_talk` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-399 `validate_speaker_on_talk`
`submission/validators/feedback.py:8-12` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `talk` | tham số | Submission \| None | `None` (falsy); đối tượng bài nói (`Submission`) có `speakers` manager hỗ trợ `.filter(pk=...).exists()` |
| `speaker` | tham số | User \| None | `None` (falsy); đối tượng diễn giả (`User`) có `pk` thuộc hoặc không thuộc `talk.speakers` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `talk` là `None`/falsy hoặc `speaker` là `None`/falsy | Trả về `None` (không lỗi) |
| `talk` và `speaker` đều có giá trị và `speaker` thuộc `talk.speakers` (`exists() == True`) | Trả về `None` (không lỗi) |
| `talk` và `speaker` đều có giá trị và `speaker` không thuộc `talk.speakers` (`exists() == False`) | Ném `ValidationError({"speaker": "This speaker is not a speaker of the given submission."})` |
