# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-186` (`SpeakerInviteForm.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/profile.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerInviteForm.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-186 `SpeakerInviteForm.clean`
`person/interfaces/forms/profile.py:233-244` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.template` | thuộc tính `self` | `MailTemplate` | mẫu email dùng để suy ra danh sách `placeholders` qua `placeholders_for_template` |
| `data["subject"]` | kết quả `super().clean()` | `str \| None` | chuỗi không rỗng hợp lệ; chuỗi rỗng / `None` / vắng mặt; chuỗi gây `forms.ValidationError` |
| `data["text"]` | kết quả `super().clean()` | `str \| None` | chuỗi không rỗng hợp lệ (bắt buộc có liên kết mời); chuỗi rỗng / `None` / vắng mặt; chuỗi gây `forms.ValidationError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `subject` và `text` đều rỗng / `None` / vắng mặt | Không gọi `validate_invitation_text`, không thêm lỗi, trả về `data` |
| `subject` và/hoặc `text` không rỗng và hợp lệ | Gọi `validate_invitation_text(value, placeholders, require_invitation_link=(field == "text"))`, không thêm lỗi, trả về `data` |
| `validate_invitation_text` ném `forms.ValidationError` cho trường nào | Gọi `self.add_error(field, exc)` cho trường đó, vẫn tiếp tục kiểm tra trường còn lại và trả về `data` |
