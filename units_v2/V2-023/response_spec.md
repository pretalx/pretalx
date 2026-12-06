# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-023` (`AddSpeakerForm.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/submission.py`

Dưới đây là đặc tả Input / Output của unit `AddSpeakerForm.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-023 `AddSpeakerForm.clean`
`orga/forms/submission.py:187-215` · phương thức · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data["speaker"]` (từ `super().clean()`) | `self` (form cleaned_data) | `SpeakerProfile` / `str` (email) / `None` / rỗng | đối tượng `SpeakerProfile` (`is_managed` bool, `effective_email` str/rỗng); chuỗi email; hoặc `None`/rỗng |
| `data["email"]` | `self` (form cleaned_data) | `str` / `None` / rỗng | chuỗi email hoặc rỗng |
| `data["send_invite"]` | `self` (form cleaned_data) | `bool` | `True`, `False` |
| `data["name"]` | `self` (form cleaned_data) | `str` / `None` / rỗng | có tên hoặc rỗng |
| `data["confirm_email_less"]` | `self` (form cleaned_data) | `bool` | `True`, `False` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `speaker` là `SpeakerProfile`, `is_managed=True`, `send_invite=True`, không có `effective_email` | Gọi `add_error("send_invite", ...)` và trả về `data` |
| `speaker` là `SpeakerProfile`, `is_managed=True`, `send_invite=True`, có `effective_email` | Gọi `_validate_invite_text(data)` và trả về `data` |
| `speaker` là `SpeakerProfile`, không thỏa `is_managed and send_invite` | Không thêm lỗi, không gọi `_validate_invite_text`, trả về `data` |
| `speaker` không phải `SpeakerProfile` nhưng khác rỗng | Gán `data["email"] = speaker`; nếu `send_invite=True` gọi `_validate_invite_text(data)`; trả về `data` |
| `speaker` rỗng, có `data["email"]` | Nếu `send_invite=True` gọi `_validate_invite_text(data)`; trả về `data` |
| Không có `email`, có `name`, `confirm_email_less=False` | Gọi `add_error("confirm_email_less", ...)` và trả về `data` |
| Không có `email`, không có `name` hoặc `confirm_email_less=True` | Không thêm lỗi, trả về `data` |
