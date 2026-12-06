# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-386` (`Question.icon_url`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/question.py`

Dưới đây là đặc tả Input / Output của unit `Question.icon_url` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-386 `Question.icon_url`
`submission/models/question.py:337-341` · thuộc tính (`@cached_property`) · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.show_icon` | thuộc tính `self` | `bool` | `True` (hiển thị biểu tượng); `False` (không hiển thị biểu tượng) |
| `self.event.slug` | thuộc tính `self` | `str` | slug hợp lệ của sự kiện (dùng khi `show_icon=True`) |
| `self.pk` | thuộc tính `self` | `int` | khóa chính của câu hỏi (dùng khi `show_icon=True`) |

**Output**: `str | None`

| Điều kiện | Kết quả |
|---|---|
| `self.show_icon` là `True` | Trả về URL từ `reverse("api:question-icon", kwargs={"event": self.event.slug, "pk": self.pk})` |
| `self.show_icon` là `False` | Trả về `None`, không gọi `reverse` |
