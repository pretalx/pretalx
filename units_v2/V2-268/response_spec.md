# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-268` (`form_field_choices`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/templatetags/history.py`

Dưới đây là đặc tả Input / Output của unit `form_field_choices` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-268 `form_field_choices`
`common/templatetags/history.py:33-38` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `field` | tham số | `forms.Field` \| Any | `forms.ChoiceField` (hoặc lớp con không phải `ModelChoiceField`); `forms.ModelChoiceField` (hoặc lớp con); field khác (`forms.CharField`, `None`, ...) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `field` không phải `forms.ChoiceField` | Trả về `{}` |
| `field` là `forms.ModelChoiceField` (hoặc lớp con) | Trả về `{}` |
| `field` là `forms.ChoiceField` (không phải `ModelChoiceField`) | Trả về `dict(field.choices)` |
