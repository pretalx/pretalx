# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-377` (`cfp_deadlines`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/cfp.py`

Dưới đây là đặc tả Input / Output của unit `cfp_deadlines` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-377 `cfp_deadlines`
`submission/domain/cfp.py:21-29` · hàm · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event.cfp.deadline` | thuộc tính `event` | `datetime \| None` | `None` (không có hạn chung); `datetime` có múi giờ |
| `event.tz` | thuộc tính `event` | `tzinfo` | múi giờ hợp lệ của sự kiện (vd. `UTC`, `Asia/Ho_Chi_Minh`) |
| `submission_types_by_deadline(event)` | dữ liệu đầu vào theo `event` | `dict[datetime, list[SubmissionType]]` | rỗng `{}`; có ≥ 1 mốc hạn với danh sách loại đề xuất |

**Output**: `list[tuple[datetime, SubmissionType | None]]`

| Điều kiện | Kết quả |
|---|---|
| `event.cfp.deadline` là `None` | Danh sách cặp `(deadline.astimezone(event.tz), submission_type)` từ `submission_types_by_deadline(event)` |
| `event.cfp.deadline` khác `None` | Danh sách trên kèm thêm `(event.cfp.deadline.astimezone(event.tz), None)` ở cuối |
