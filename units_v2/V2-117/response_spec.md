# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-117` (`ReviewAssignmentForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewAssignmentForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-117 `ReviewAssignmentForm.__init__`
`orga/forms/review.py:36-70` · phương thức (khởi tạo) · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `review_mapping` | tham số | dict hoặc rỗng | — |
| `reviewers` | tham số | QuerySet hoặc `None` | `None`; có |
| `submissions` | tham số | QuerySet hoặc `None` | `None`; có |
| nhóm review của sự kiện | DB | list `Team` | giới hạn track / không giới hạn |

**Output** (trạng thái form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `review_mapping` = giá trị truyền vào hoặc `{}` |
| `reviewers` = `None` | Người review của sự kiện, theo tên |
| `submissions` = `None` | Bài của sự kiện, theo tiêu đề |
| Nhóm giới hạn track | Thành viên được thêm vào `reviewers_by_track[track]` cho từng track |
| Nhóm không giới hạn | Thành viên được thêm vào `reviewers_by_track[None]` |
