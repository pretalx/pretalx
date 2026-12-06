# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-099` (`has_reviewer_access`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/rules.py`

Dưới đây là đặc tả Input / Output của unit `has_reviewer_access` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-099 `has_reviewer_access`
`submission/rules.py:156-175` · hàm (`@rules.predicate`) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | User \| None | `None`; người dùng ẩn danh (`is_anonymous=True`); người dùng đã đăng nhập (`is_anonymous=False`) |
| `obj` | tham số | Submission / Review / Any | đối tượng có thuộc tính `.submission` (được mở bọc) hoặc trực tiếp là `Submission`; thuộc tính `.event` tồn tại, là `None`, hoặc ném `AttributeError`/`ObjectDoesNotExist` |
| `event.active_review_phase` | thuộc tính `obj.event` | ReviewPhase \| None | `None`; phase có `proposal_visibility == "all"`; phase có `proposal_visibility == "assigned"` (khác `"all"`) |
| `user.get_permissions_for_event(event)` | phương thức `user` | set[str] | chứa `"is_reviewer"`; không chứa `"is_reviewer"` |
| `user.get_reviewer_tracks(event)` | phương thức `user` | Iterable[int] \| None | `None` (mọi track); tập/danh sách chứa `obj.track_id`; tập/danh sách không chứa `obj.track_id` |
| `obj.assigned_reviewers.all()` | phương thức `obj` | Iterable[User] | chứa `user`; không chứa `user` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `user` là `None` hoặc `user.is_anonymous` là `True` | `False` |
| Truy cập `obj.event` ném `AttributeError` hoặc `ObjectDoesNotExist`, hoặc `event` rỗng, hoặc không có `active_review_phase`, hoặc `user` không có quyền `"is_reviewer"` | `False` |
| `proposal_visibility == "all"` và `user.get_reviewer_tracks(event) is None` | `True` |
| `proposal_visibility == "all"` và `reviewer_tracks` khác `None` | `True` nếu `getattr(obj, "track_id", None) in reviewer_tracks`, ngược lại `False` |
| `proposal_visibility != "all"` | `True` nếu `user in obj.assigned_reviewers.all()`, ngược lại `False` |
