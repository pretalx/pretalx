# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-240` (`ProfilePictureField.has_changed`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/fields.py`

Dưới đây là đặc tả Input / Output của unit `ProfilePictureField.has_changed` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-240 `ProfilePictureField.has_changed`
`common/forms/fields.py:352-355` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `initial` | tham số | Any | giá trị ban đầu của ảnh đại diện (không dùng trong logic so sánh) |
| `data` | tham số | Any | không phải `dict` (`None`, `str`, `list`, ...); hoặc `dict` có khóa `"action"` mang giá trị `"keep"`, khác `"keep"` (vd. `"upload"`, `"delete"`, `"gravatar"`), hoặc không có khóa `"action"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `data` không phải là `dict` | `False` |
| `data` là `dict` và `data.get("action", "keep") == "keep"` (bao gồm thiếu khóa `"action"`) | `False` |
| `data` là `dict` và `data.get("action", "keep") != "keep"` | `True` |
