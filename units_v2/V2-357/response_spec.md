# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-357` (`SubmissionStats.raw_submission_timeline_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionStats.raw_submission_timeline_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-357 `SubmissionStats.raw_submission_timeline_data`
`orga/views/submission.py:1088-1112` · thuộc tính (@cached_property) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.submissions` | thuộc tính `self` | `Iterable[Submission]` | rỗng `[]`; có ≥ 1 submission có thuộc tính `id` |
| `self.request.event` | thuộc tính `self.request` | `Event` | đối tượng sự kiện có múi giờ `tz` (`tzinfo`) dùng để lọc `ActivityLog` và đổi `timestamp` sang ngày địa phương |
| Bản ghi `ActivityLog` (`action_type="pretalx.submission.create"`) | trạng thái CSDL / stub ORM | `Iterable[ActivityLog]` | 0 ngày khác nhau; đúng 1 ngày khác nhau; ≥ 2 ngày khác nhau (liên tiếp hoặc có ngày trống ở giữa) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Số ngày khác nhau sau khi quy đổi múi giờ ≤ 1 (`0` hoặc `1` ngày) | Trả về `None` |
| Số ngày khác nhau ≥ 2 | Trả về `list[dict]` dạng `[{"x": "YYYY-MM-DD", "y": count}, ...]` liên tục từ `min(dates)` đến `max(dates)` (ngày không có log có `y=0`), sắp xếp tăng dần theo `"x"` |
