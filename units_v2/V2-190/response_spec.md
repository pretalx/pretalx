# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-190` (`validate_email_unique`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/validators.py`

Dưới đây là đặc tả Input / Output của unit `validate_email_unique` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-190 `validate_email_unique`
`person/validators.py:8-27` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `email` | tham số | `str` | địa chỉ email chưa trùng với người dùng nào khác (so khớp không phân biệt hoa/thường `iexact`); hoặc đã trùng với người dùng khác |
| `exclude_user` | tham số từ khóa | `User \| None` | `None` (mặc định, kiểm tra trên toàn bộ `User.objects.all()`); hoặc đối tượng người dùng có thuộc tính `pk` (loại trừ `pk=exclude_user.pk` trước khi kiểm tra trùng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bản ghi `User` nào (sau khi loại trừ `exclude_user` nếu khác `None`) khớp `email__iexact=email` | Trả về `None` (không lỗi) |
| Tồn tại ít nhất 1 bản ghi `User` khớp `email__iexact=email` | Ném `django.core.exceptions.ValidationError` với từ điển lỗi `{"email": "There already exists an account for this email address. Please choose a different email address."}` |
