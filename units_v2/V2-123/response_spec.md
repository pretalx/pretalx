# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-123` (`UserForm.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/auth.py`

Dưới đây là đặc tả Input / Output của unit `UserForm.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-123 `UserForm.clean`
`person/interfaces/forms/auth.py:399-419` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` (từ `super().clean()`) | trạng thái đầu vào form | `dict` | đủ cặp đăng nhập (`login_email`, `login_password`); đủ bộ đăng ký (`register_email`, `register_password`, `register_name`); đủ cả hai; thiếu cả hai (rỗng hoặc điền thiếu trường) |
| `self._is_rate_limited()` | trạng thái `self` | `bool` | `False` (chưa bị giới hạn tốc độ); `True` (đang bị giới hạn tốc độ) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không đủ cả đăng nhập lẫn đăng ký | Ném `ValidationError(self.FIELDS_ERROR)` |
| Đủ đăng nhập hoặc đăng ký nhưng `self._is_rate_limited()` là `True` | Ném `ValidationError(self.error_messages["rate_limit"], code="rate_limit")` |
| Không bị giới hạn và đủ thông tin đăng nhập (kể cả khi đủ đăng ký) | Trả về kết quả của `self._clean_login(data)`; `self.is_registration` giữ nguyên `False` |
| Không bị giới hạn, không đủ đăng nhập, đủ thông tin đăng ký | Gán `self.is_registration = True` và trả về kết quả của `self._clean_register(data)` |
