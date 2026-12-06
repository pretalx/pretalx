# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-360` (`create_user`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/user.py`

Dưới đây là đặc tả Input / Output của unit `create_user` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-360 `create_user`
`person/domain/user.py:30-46` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `email` | tham số từ khóa bắt buộc | `str` | địa chỉ email của người dùng |
| `name` | tham số từ khóa (mặc định `""`) | `str \| None` | rỗng `""` / `None` / chỉ khoảng trắng; chuỗi có hoặc không có khoảng trắng đầu cuối |
| `password` | tham số từ khóa (mặc định `None`) | `str \| None` | `None` (mật khẩu không thể dùng); chuỗi mật khẩu bất kỳ khác `None` |
| `**kwargs` | tham số từ khóa mở rộng | `dict` | không chứa `locale`/`timezone` (dùng mặc định từ `get_language()` và `timezone.get_current_timezone_name()`); hoặc chứa tường minh `locale`/`timezone` và các thuộc tính khác chuyển tiếp cho `User(...)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `password is None` | Chuẩn hóa `name = (name or "").strip()`, điền mặc định `locale` và `timezone`, khởi tạo `User(email=email, name=name, **kwargs)`, gọi `user.set_unusable_password()`, `user.clean()`, `user.save()` và trả về `user` |
| `password is not None` | Như trên nhưng gọi `user.set_password(password)` thay cho `set_unusable_password()` |
