# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-396` (`Submission.signup_places_left`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/submission.py`

Dưới đây là đặc tả Input / Output của unit `Submission.signup_places_left` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-396 `Submission.signup_places_left`
`submission/models/submission.py:724-728` · thuộc tính (`@cached_property`) · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.effective_signup_capacity` | thuộc tính `self` | `int \| None` | `None` (không giới hạn); số nguyên `>= 0` |
| `self.confirmed_signup_count` | thuộc tính `self` | `int` | số nguyên `>= 0` (nhỏ hơn, bằng, hoặc lớn hơn `effective_signup_capacity`) |

**Output**: `int | None`

| Điều kiện | Kết quả |
|---|---|
| `self.effective_signup_capacity` là `None` | `None` |
| `self.effective_signup_capacity` là số nguyên và `capacity > confirmed_signup_count` | `capacity - confirmed_signup_count` |
| `self.effective_signup_capacity` là số nguyên và `capacity <= confirmed_signup_count` | `0` |
