# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-261` (`BooleanFilter.selected_values`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/filters.py`

Dưới đây là đặc tả Input / Output của unit `BooleanFilter.selected_values` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-261 `BooleanFilter.selected_values`
`common/tables/filters.py:395-398` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bool \| None \| Any | `None`; giá trị truthy (`True`, ...); giá trị falsy khác `None` (`False`, `0`, `""`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value is None` | Trả về `[EMPTY_VALUE]` (`["__none__"]`) |
| `value` không phải `None` và truthy | Trả về `["true"]` |
| `value` không phải `None` và falsy | Trả về `["false"]` |
