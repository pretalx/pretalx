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
