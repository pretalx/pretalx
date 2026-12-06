# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-363` (`SpeakerLoginInfoForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/auth.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerLoginInfoForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-363 `SpeakerLoginInfoForm.__init__`
`person/interfaces/forms/auth.py:151-173` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | tham số từ khóa bắt buộc | `SpeakerProfile` | có `email`, `user` (với `user.email`), `event` |
| `kwargs["initial"]` | tham số từ khóa | `dict` | chưa truyền / chưa có khóa `"contact_email"`; hoặc đã có khóa `"contact_email"` |
| `self.fields["email"].disabled` | trạng thái sau `super().__init__` | `bool` | `False` (trường email cho phép sửa); `True` (trường email bị khóa) |
| `self.fields["contact_email"].widget.attrs` | trạng thái sau `super().__init__` | `dict` | chưa có `"placeholder"`; hoặc đã có `"placeholder"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Khởi tạo với `speaker` (và `initial` chưa có `"contact_email"`) | Gán `self.speaker = speaker`, đặt `initial["contact_email"] = speaker.email`, gọi `super().__init__(*args, user=speaker.user, **kwargs)`, đặt `self.email_change_context = {"event": speaker.event, "orga": False}`, đặt `old_password.required = False` + `help_text`, đặt `contact_email.widget.attrs["placeholder"] = self.user.email` (nếu chưa có) và `contact_email.help_text` chứa `self.user.email` |
| `self.fields["email"].disabled` là `False` | Cập nhật `self.fields["email"].help_text` sang chuỗi giải thích về login/password reset và contact email |
| `self.fields["email"].disabled` là `True` | Giữ nguyên `self.fields["email"].help_text` từ lớp cha |
| `initial` đã chứa `"contact_email"` | Không ghi đè `initial["contact_email"]` |
