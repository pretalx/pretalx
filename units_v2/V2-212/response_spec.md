# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-212` (`ReviewWriteSerializer.validate_submission`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewWriteSerializer.validate_submission` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-212 `ReviewWriteSerializer.validate_submission`
`api/serializers/review.py:118-123` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | `Submission` (object) | bài nộp cần đánh giá |
| `self.event.reviews` & `self.context["request"].user` | self | ORM manager / user | chưa tồn tại review của `user` cho `value` trong `self.event`; đã tồn tại review của `user` cho `value` trong `self.event` |

**Output**: `value` hoặc ném `rest_framework.exceptions.ValidationError`

| Điều kiện | Kết quả |
|---|---|
| `self.event.reviews.filter(user=self.context["request"].user, submission=value).exists()` là `True` | Ném `ValidationError("You have already reviewed this submission.")` |
| Ngược lại (`exists()` là `False`) | Trả về chính `value` |
