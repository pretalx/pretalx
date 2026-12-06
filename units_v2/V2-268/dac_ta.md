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
