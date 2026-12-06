# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-095` (`submissions_for_reviewer`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/queries/submission.py`

Dưới đây là đặc tả Input / Output của unit `submissions_for_reviewer` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-095 `submissions_for_reviewer`
`submission/domain/queries/submission.py:331-343` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `queryset` | tham số | QuerySet[Submission] | tập bài nộp đầu vào cần lọc |
| `event.active_review_phase` | thuộc tính tham số `event` | ReviewPhase \| None | `None`; phase có `proposal_visibility == "assigned"`; phase có `proposal_visibility == "all"` (khác `"assigned"`) |
| `user.is_anonymous` | thuộc tính tham số `user` | bool | `True` (khách ẩn danh); `False` (đã đăng nhập) |
| `user.get_permissions_for_event(event)` | phương thức tham số `user` | set[str] | chứa `"is_reviewer"`; không chứa `"is_reviewer"` |
| `user.get_reviewer_tracks(event)` | phương thức tham số `user` | Iterable[Track] \| None | `None` (mọi track); danh sách/QuerySet track giới hạn |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `user.is_anonymous` là `True` hoặc `"is_reviewer"` không nằm trong quyền của `user` | Trả về `event.submissions.none()` ngay lập tức |
| `event.active_review_phase` là `None` | Thay `queryset = event.submissions.none()`, tiếp tục loại bài của chính `user`, gọi `annotate_assigned_reviews`, lọc theo `reviewer_tracks` (nếu khác `None`) và trả về |
| Có `active_review_phase` với `proposal_visibility == "assigned"` | Loại bài của chính `user`, gọi `annotate_assigned_reviews`, trả về `queryset.filter(is_assigned__gte=1)` (không lọc theo `reviewer_tracks`) |
| Có `active_review_phase` với `proposal_visibility != "assigned"` và `reviewer_tracks` khác `None` | Loại bài của chính `user`, gọi `annotate_assigned_reviews`, trả về `queryset.filter(track__in=reviewer_tracks)` |
| Có `active_review_phase` với `proposal_visibility != "assigned"` và `reviewer_tracks is None` | Loại bài của chính `user`, gọi `annotate_assigned_reviews`, trả về `queryset` không lọc thêm track |
