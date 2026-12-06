# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-198` (`Review.display_score`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/review.py`

Dưới đây là đặc tả Input / Output của unit `Review.display_score` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-198 `Review.display_score`
`submission/models/review.py:171-177` · thuộc tính (@cached_property) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.score` | thuộc tính `self` | `Decimal \| float \| int \| None` | `None`; số có phần thập phân bằng 0 (số nguyên hoặc `x.00`); số thập phân có phần thập phân khác 0 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.score is None` | Trả về `"×"` |
| `int(self.score) == self.score` | Trả về `str(int(self.score))` (không có phần thập phân) |
| `int(self.score) != self.score` | Trả về `str(self.score)` |
