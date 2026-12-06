# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-239` (`CssField.bound_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/fields.py`

Dưới đây là đặc tả Input / Output của unit `CssField.bound_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-239 `CssField.bound_data`
`common/forms/fields.py:244-248` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.disabled` | thuộc tính `self` | bool | `True` (trường bị vô hiệu hóa); `False` (trường cho phép chỉnh sửa) |
| `data` | tham số | Any (`list \| tuple \| None`) | dữ liệu gửi lên form được giải nén qua `self._unpack(data)` thành `(_upload, text)` |
| `initial` | tham số | Any | giá trị ban đầu của trường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.disabled` là `True` | Trả về `initial` (không gọi `self._unpack(data)`) |
| `self.disabled` là `False` | Gọi `_upload, text = self._unpack(data)` và trả về `[initial, text]` |
