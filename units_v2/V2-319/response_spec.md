# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-319` (`ReviewTable.submissions_reviewed`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/submission.py`

Dưới đây là đặc tả Input / Output của unit `ReviewTable.submissions_reviewed` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-319 `ReviewTable.submissions_reviewed`
`orga/tables/submission.py:753-758` · thuộc tính (`@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request_user` | thuộc tính `self` | User \| None | `None`; đối tượng chưa lưu (`pk` là `None` hoặc `0`); đối tượng người dùng hợp lệ (`pk > 0`) |
| `self.event` | thuộc tính `self` | Event | sự kiện hiện tại dùng để lọc `submission__event` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.request_user` falsy (`None`) hoặc `self.request_user.pk` falsy (`None`, `0`) | Trả về `Review.objects.none()` |
| `self.request_user` truthy và `self.request_user.pk` truthy | Trả về `Review.objects.filter(user=self.request_user, submission__event=self.event).values_list("submission_id", flat=True)` |
