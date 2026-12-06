# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-364` (`SpeakerLoginInfoForm.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/auth.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerLoginInfoForm.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-364 `SpeakerLoginInfoForm.save`
`person/interfaces/forms/auth.py:203-209` · phương thức (@transaction.atomic) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.changed_data` | thuộc tính `self` | `list[str]` | chứa `"contact_email"`; không chứa `"contact_email"` |
| `self.cleaned_data` | thuộc tính `self` | `dict` | có `"contact_email"` là chuỗi không rỗng; chuỗi rỗng `""` hoặc `None` / vắng mặt |
| `self.speaker` | thuộc tính `self` | `SpeakerProfile` | có thuộc tính `email` (giá trị cũ) và phương thức `save(update_fields=...)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `"contact_email"` trong `self.changed_data` và `cleaned_data.get("contact_email")` truthy | Gọi `super().save()`, cập nhật `self.speaker.email` sang giá trị mới, gọi `self.speaker.save(update_fields=["email"])`, gọi `apply_speaker_profile_changes(self.speaker, ["email"], old_email=old_email)` |
| `"contact_email"` trong `self.changed_data` và `cleaned_data.get("contact_email")` falsy (`""` / `None`) | Như trên, với `self.speaker.email = None` |
| `"contact_email"` không trong `self.changed_data` | Chỉ gọi `super().save()`, không sửa `self.speaker.email`, không gọi `self.speaker.save` và không gọi `apply_speaker_profile_changes` |
