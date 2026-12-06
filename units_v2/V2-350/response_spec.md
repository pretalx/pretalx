# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-350` (`SubmissionViewMixin.submission_comment_count`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionViewMixin.submission_comment_count` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-350 `SubmissionViewMixin.submission_comment_count`
`orga/views/submission.py:169-175` · thuộc tính (`@context`, `@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.submission` | trạng thái `self` | `Submission \| None` | `None` hoặc đối tượng bài nộp |
| `self.submission.pk` | trạng thái `self.submission` | `int \| None` | `None`, `0` (chưa lưu / falsy), hoặc số nguyên dương (`>= 1`) |
| `self.request.event.get_feature_flag("use_submission_comments")` | trạng thái `self.request` | `bool` | `True` (bật tính năng bình luận) hoặc `False` (tắt) |
| `self.submission.comments.count()` | trạng thái `self.submission` | `int` | số lượng bình luận (`>= 0`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.submission` truthy, `self.submission.pk` truthy, và `use_submission_comments` là `True` | Trả về `self.submission.comments.count()` (`int >= 0`) |
| Bất kỳ điều kiện nào trên sai (`submission` là `None`, `pk` falsy, hoặc cờ tính năng `False`) | Trả về `None` (không gọi `comments.count()`) |
