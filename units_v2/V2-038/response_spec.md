# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-038` (`SubmissionStateChange.form_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionStateChange.form_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-038 `SubmissionStateChange.form_valid`
`orga/views/submission.py:254-305` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form.cleaned_data["pending"]` | tham số `form` | `bool` | `True`, `False` |
| `self._target` | `self` | `SubmissionStates` | trạng thái đích cần chuyển |
| `self.object.state`, `self.object.pending_state` | `self` | `SubmissionStates` / `None` | trạng thái hiện tại và trạng thái chờ xử lý của bài nộp |
| `self.do(pending=...)` | `self` | hành vi chuyển trạng thái | thành công (cập nhật `self.object.state`) hoặc ném `SubmissionError` |
| `self.request.event.queued_mails` | `self.request` | QuerySet | có hoặc không có email nháp (`DRAFT`) trùng mẫu `SUBMISSION_ACCEPT`/`SUBMISSION_REJECT` gửi cho diễn giả |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._target == self.object.state` và `pending=True` | Gọi `messages.info(...)`, không gọi `self.do`, redirect tới `self.get_success_url()` |
| `self._target == self.object.state`, `pending=False`, `not self.object.pending_state` | Không gọi `self.do`, redirect tới `self.get_success_url()` |
| `self.do(pending=pending)` ném `SubmissionError` | Gọi `messages.error(request, str(e))`, redirect tới `self.get_success_url()` |
| `self.do(pending=True)` thành công | Redirect tới `self.get_success_url()` (không kiểm tra email chờ) |
| `self.do(pending=False)` thành công, chuyển `ACCEPTED↔REJECTED`, có `template` và `pending_emails.exists() == True` | Gọi `messages.warning(...)`, redirect tới `self.get_success_url()` |
| `self.do(pending=False)` thành công, chuyển trạng thái khác hoặc không có email chờ | Không gọi `messages.warning`, redirect tới `self.get_success_url()` |
