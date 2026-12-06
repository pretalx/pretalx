# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-389` (`ReviewPhase.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewPhase.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-389 `ReviewPhase.clean`
`submission/models/review.py:266-271` · phương thức · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.start` | thuộc tính `self` | `datetime \| None` | `None`; thời điểm bắt đầu hợp lệ (`start <= end` hoặc `end is None`); thời điểm không hợp lệ (`start > end`) |
| `self.end` | thuộc tính `self` | `datetime \| None` | `None`; thời điểm kết thúc hợp lệ (`end >= start` hoặc `start is None`); thời điểm không hợp lệ (`end < start`) |

**Output**: `None` hoặc ném `ValidationError`

| Điều kiện | Kết quả |
|---|---|
| Cả `self.start` và `self.end` khác `None` và `self.start > self.end` | Gọi `super().clean()` rồi ném `ValidationError({"end": _("The end of a phase has to be after its start.")})` |
| `self.start` là `None`, hoặc `self.end` là `None`, hoặc `self.start <= self.end` | Gọi `super().clean()` và trả về `None` (không lỗi) |
