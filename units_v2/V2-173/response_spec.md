# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-173` (`AddSpeakerForm.add_speaker_to`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/submission.py`

Dưới đây là đặc tả Input / Output của unit `AddSpeakerForm.add_speaker_to` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-173 `AddSpeakerForm.add_speaker_to`
`orga/forms/submission.py:270-281` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.has_speaker_data` | thuộc tính `self` | `bool` | `False` (không có dữ liệu diễn giả); `True` (có dữ liệu diễn giả) |
| `submission` | tham số | `Submission` | bài tham luận cần thêm diễn giả |
| `user` | tham số keyword-only (mặc định `None`) | `User \| None` | người thực hiện thao tác (`None` hoặc `User`) |
| `speaker.user_id` (từ `self._resolve_speaker(user)`) | trạng thái đầu vào `self` | `int \| None` | khác `None`/0 (diễn giả đã có tài khoản user); `None` (hồ sơ quản lý chưa gắn user) |
| `self.cleaned_data.get("locale")` | thuộc tính `self` | `str \| None` | chuỗi ngôn ngữ không rỗng (vd. `"de"`); rỗng (`""`) hoặc `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.has_speaker_data` là `False` | Trả về `None`, không gọi `_resolve_speaker`, `add_speaker`, `notify_speaker_added`, `_send_invite_if_requested` |
| `self.has_speaker_data` là `True` và `speaker.user_id` có giá trị | Gọi `add_speaker(submission, speaker, log_user=user)` và `notify_speaker_added(submission, speaker, locale=cleaned_data.get("locale") or None)`, trả về `speaker` |
| `self.has_speaker_data` là `True` và `speaker.user_id` falsy (`None`) | Gọi `add_speaker(submission, speaker, log_user=user)` và `self._send_invite_if_requested(speaker, submission=submission, user=user)`, trả về `speaker` |
