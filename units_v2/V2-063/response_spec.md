# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-063` (`CfPForm.clean_count_length_in`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/cfp.py`

Dưới đây là đặc tả Input / Output của unit `CfPForm.clean_count_length_in` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-063 `CfPForm.clean_count_length_in`
`orga/forms/cfp.py:103-128` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.cleaned_data["count_length_in"]` | thuộc tính `self` | str | `"chars"`; khác `"chars"` (vd: `"words"`) |
| `self.instance.fields` | thuộc tính `self` | dict[str, dict] | rỗng; chứa khóa ngoài `CONFIGURABLE_LENGTH_FIELDS`; chứa khóa trong `CONFIGURABLE_LENGTH_FIELDS` (`title`, `abstract`, `description`, `notes`, `biography`) với `min_length` / `max_length` là `int \| None` |
| `get_length_field(field_key)` | phụ thuộc module | Field | có `max_length` dương (vd: 200) hoặc `None` / `0` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `count_length_in != "chars"` | Trả về `count_length_in` ngay (không kiểm tra `fields`) |
| `count_length_in == "chars"`, mọi trường cấu hình độ dài có `max_length` đều thỏa `max(min_length or 0, max_length or 0) <= model_field.max_length` | Trả về `"chars"` |
| `count_length_in == "chars"`, có trường trong `CONFIGURABLE_LENGTH_FIELDS` có `model_field.max_length` và `max(min_length or 0, max_length or 0) > model_field.max_length` | Ném `forms.ValidationError` thông báo độ dài cấu hình vượt quá `max_length` của trường |
