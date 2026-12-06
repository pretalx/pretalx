# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-137` (`SubmissionViewSet.get_unversioned_serializer_class`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionViewSet.get_unversioned_serializer_class` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-137 `SubmissionViewSet.get_unversioned_serializer_class`
`api/views/submission.py:222-227` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.can_change_submissions` | thuộc tính `self` | `bool` | `True` (có quyền chỉnh sửa bài nộp) hoặc `False` |
| `self.is_orga` | thuộc tính `self` | `bool` | `True` (là thành viên tổ chức/reviewer) hoặc `False` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.can_change_submissions` là `True` | Trả về lớp `SubmissionOrgaSerializer` (không phụ thuộc `self.is_orga`) |
| `self.can_change_submissions` là `False` và `self.is_orga` là `True` | Trả về lớp `SubmissionReviewerSerializer` |
| `self.can_change_submissions` là `False` và `self.is_orga` là `False` | Trả về lớp `SubmissionSerializer` |
