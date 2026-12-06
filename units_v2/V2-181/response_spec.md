# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-181` (`ReviewViewMixin.read_only`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewViewMixin.read_only` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-181 `ReviewViewMixin.read_only`
`orga/views/review.py:520-531` · thuộc tính (`@context`, `@cached_property`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.submission.speakers.filter(user=self.request.user).exists()` | thuộc tính `self` | `bool` | `True` (user là diễn giả của submission); `False` (không phải diễn giả) |
| `self.object` & `self.object._state.adding` | thuộc tính `self` | đối tượng Review \| `None`, `bool` | đối tượng đã lưu (`object` truthy và `_state.adding == False`); chưa tồn tại hoặc đang tạo mới (`object is None` hoặc `_state.adding == True`) |
| `self.get_object()` | phương thức `self` | đối tượng Review \| `None` | đối tượng review hiện tại hoặc `None` (khi đó dùng `self.submission`) |
| `self.request.user.has_perm(perm, obj)` | thuộc tính `self` | `bool` | `True` (có quyền); `False` (không có quyền) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| User là speaker của `self.submission` | `True` (chỉ đọc, không kiểm tra `has_perm`) |
| Không phải speaker; `self.object` đã tồn tại (`not _state.adding`) | `not self.request.user.has_perm("submission.update_review", self.get_object())` |
| Không phải speaker; `self.object` là `None` hoặc `_state.adding == True` | `not self.request.user.has_perm("submission.review_submission", self.get_object() or self.submission)` |
