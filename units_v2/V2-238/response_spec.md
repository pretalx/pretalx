# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-238` (`CssField.has_changed`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/fields.py`

Dưới đây là đặc tả Input / Output của unit `CssField.has_changed` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-238 `CssField.has_changed`
`common/forms/fields.py:238-242` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.disabled` | self | bool | True; False |
| `data` | tham số | cặp (file tải lên, văn bản) | có file; không có file |
| `initial` | tham số | giá trị ban đầu | văn bản ban đầu giống / khác văn bản mới |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trường bị vô hiệu hóa | `False` |
| Có file tải lên | `True` |
| Không có file, văn bản khác văn bản ban đầu | `True` |
| Không có file, văn bản giống văn bản ban đầu | `False` |
