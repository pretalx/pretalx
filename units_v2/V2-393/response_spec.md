# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-393` (`Submission.display_title_with_speakers`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/submission.py`

Dưới đây là đặc tả Input / Output của unit `Submission.display_title_with_speakers` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-393 `Submission.display_title_with_speakers`
`submission/models/submission.py:587-595` · thuộc tính (`@cached_property`) · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.title` | thuộc tính `self` | `str` | tiêu đề bài trình bày (rỗng hoặc không rỗng) |
| `self.sorted_speakers` | thuộc tính `self` | `Sequence` | rỗng (`[]`, không có diễn giả); không rỗng (có ít nhất 1 diễn giả) |
| `self.display_speaker_names` | thuộc tính `self` | `str` | chuỗi tên các diễn giả (dùng khi `sorted_speakers` không rỗng) |

**Output**: `str`

| Điều kiện | Kết quả |
|---|---|
| `self.sorted_speakers` rỗng (falsy) | Trả về `f"{phrases.base.quotation_open}{self.title}{phrases.base.quotation_close}"` |
| `self.sorted_speakers` không rỗng (truthy) | Trả về `_("{title_in_quotes} by {list_of_speakers}").format(title_in_quotes=title, list_of_speakers=self.display_speaker_names)` |
