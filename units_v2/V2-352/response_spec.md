# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-352` (`SubmissionSpeakers.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionSpeakers.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-352 `SubmissionSpeakers.post`
`orga/views/submission.py:475-478` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user.has_perm("submission.update_submission", self.object)` | tham số `request` và `self.object` | `bool` | `True` (có quyền cập nhật bài nộp) hoặc `False` (không có quyền) |
| `self.object` | trạng thái `self` | `Submission` | đối tượng bài nộp cần kiểm tra quyền |
| `*args, **kwargs` | tham số | vị trí / từ khóa | tham số chuyển tiếp cho `super().post` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.user.has_perm("submission.update_submission", self.object)` là `False` | Ném ngoại lệ `Http404`; không gọi `super().post` |
| `request.user.has_perm("submission.update_submission", self.object)` là `True` | Gọi và trả về `super().post(request, *args, **kwargs)` |
