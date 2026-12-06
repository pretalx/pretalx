# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-354` (`SubmissionContent.new_speaker_form`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionContent.new_speaker_form` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-354 `SubmissionContent.new_speaker_form`
`orga/views/submission.py:608-614` · thuộc tính (@context, @cached_property) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.submission` | thuộc tính `self` | `Submission \| None` | `None` (chưa có submission — tạo mới); đối tượng submission (chỉnh sửa) |
| `self.request.method` | thuộc tính `self.request` | `str` | `"POST"`; phương thức khác (ví dụ `"GET"`) |
| `self.request.POST` | thuộc tính `self.request` | `QueryDict \| dict` | dữ liệu biểu mẫu gửi lên khi `method == "POST"` |
| `self.request.event` | thuộc tính `self.request` | `Event` | sự kiện hiện tại truyền vào `AddSpeakerForm` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.submission` falsy (`None`) và `self.request.method == "POST"` | Trả về `AddSpeakerForm(data=self.request.POST, event=self.request.event, prefix="speaker")` |
| `self.submission` falsy (`None`) và `self.request.method != "POST"` | Trả về `AddSpeakerForm(data=None, event=self.request.event, prefix="speaker")` |
| `self.submission` truthy (đã có submission) | Trả về `None`, không khởi tạo `AddSpeakerForm` |
