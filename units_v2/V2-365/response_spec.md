# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-365` (`UserForm.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/auth.py`

Dưới đây là đặc tả Input / Output của unit `UserForm.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-365 `UserForm.save`
`person/interfaces/forms/auth.py:421-432` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.cleaned_data` | trạng thái `self` | dict | có `"user_id"` khác falsy; hoặc không có / falsy `"user_id"` kèm `"register_email"`, `"register_name"`, `"register_password"`; hoặc thiếu khóa đăng ký bắt buộc |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.cleaned_data.get("user_id")` là giá trị truthy | Trả về `user_id` đó, không gọi `create_user` |
| `self.cleaned_data.get("user_id")` là `None`/falsy/không có và đủ các khóa đăng ký | Gọi `create_user(email=..., name=..., password=...)`, gán `self.cleaned_data["user_id"] = user.pk`, trả về `user.pk` |
| Không có `"user_id"` và thiếu khóa `"register_email"` / `"register_name"` / `"register_password"` | Ném `KeyError` |
