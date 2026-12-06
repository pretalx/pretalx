# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-260` (`MultiChoiceFilter.get_widget`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/filters.py`

Dưới đây là đặc tả Input / Output của unit `MultiChoiceFilter.get_widget` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-260 `MultiChoiceFilter.get_widget`
`common/tables/filters.py:255-266` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.with_counts` | thuộc tính `self` | bool | `True` (hiển thị bộ đếm); `False` (không hiển thị bộ đếm) |
| `self.label` | thuộc tính `self` | str \| None | chuỗi không rỗng; `None` hoặc `""` |
| `self.choices` | thuộc tính `self` | list[FilterChoice] | rỗng `[]`; có phần tử với `value`, `label`, `count` (`int` ≥ 0 hoặc `None`) |
| `self._colors()` | phương thức `self` | str \| None | trường màu truyền vào `color_field` của widget |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.with_counts` là `True` | Trả về `SelectMultipleWithCount` với `attrs={"title": str(self.label or ""), "data-deferred": "true"}`, `color_field=self._colors()`, và `widget.choices = [(c.value, CountableOption(c.label, c.count or 0)) ...]` |
| `self.with_counts` là `False` | Trả về `EnhancedSelectMultiple` với cùng `attrs` và `color_field`, `widget.choices = [(c.value, c.label) ...]` |
