# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-185` (`SpeakerProfileForm.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/profile.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerProfileForm.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-185 `SpeakerProfileForm.save`
`person/interfaces/forms/profile.py:158-173` · phương thức (`@transaction.atomic`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.cleaned_data` | thuộc tính `self` | `dict` | có `"name"` (bắt buộc), tùy chọn `"avatar"`, `"availabilities"`; thiếu `"name"` → `KeyError` |
| `self.fields` | thuộc tính `self` | `dict` | không có `"avatar"` & `"availabilities"`; chỉ có `"avatar"`; chỉ có `"availabilities"`; có cả hai |
| `self.instance` | thuộc tính `self` | đối tượng User | được gán `.name = self.cleaned_data["name"]` và trả về |
| `self.user`, `self.changed_data`, `self.initial` | thuộc tính `self` | đối tượng User, `list[str]`, `dict` | truyền cho `fields["avatar"].save(...)` và `apply_speaker_profile_changes(...)` |
| `**kwargs` | tham số | `dict` | chuyển tiếp cho `super().save(**kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Hợp lệ, không có `"avatar"` và `"availabilities"` trong `self.fields` | Cập nhật `self.instance.name`, gọi `super().save(**kwargs)`, gọi `apply_speaker_profile_changes(self.instance, self.changed_data, old_email=self.initial.get("email"))`, trả về `self.instance` |
| `"avatar" in self.fields` | Gọi thêm `self.fields["avatar"].save(self.instance, self.user, self.cleaned_data.get("avatar"))` |
| `"availabilities" in self.fields` | Gọi thêm `self.fields["availabilities"].save(self.instance, self.cleaned_data.get("availabilities"))` |
| Thiếu `"name"` trong `self.cleaned_data` | Ném `KeyError` |
