# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-388` (`ReviewScoreCategory.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewScoreCategory.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-388 `ReviewScoreCategory.clean`
`submission/models/review.py:60-65` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `is_independent` | self | bool | True; False |
| hạng mục đã lưu | self | bool | mới; đã lưu |
| hạng mục không độc lập khác | DB | — | còn; không còn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Độc lập, đã lưu, không còn hạng mục không độc lập khác | `ValidationError` |
| Còn lại | `None` |
