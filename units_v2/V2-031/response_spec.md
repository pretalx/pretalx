# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-031` (`JSONSerializer.format_value`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/export.py`

Dưới đây là đặc tả Input / Output của unit `JSONSerializer.format_value` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-031 `JSONSerializer.format_value`
`common/tables/export.py:169-182` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | bất kỳ | `LazyI18nString`; `list`/`tuple`/`set`; `dt.datetime`; `dt.date`/`dt.time`; `Decimal`; `None`/`bool`/`int`/`float`/`str`/`dict`; đối tượng tùy ý khác |
| `self.locale` | `self` | `str` / `None` | có ngôn ngữ (truthy) hoặc rỗng/`None` (falsy) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `isinstance(value, LazyI18nString)` | `str(value)` nếu `self.locale` truthy; ngược lại giữ nguyên `value` |
| `isinstance(value, (list, tuple, set))` | `list` gồm `self.format_value(entry)` cho từng phần tử |
| `isinstance(value, dt.datetime)` | `_localize_datetime(value).isoformat()` |
| `isinstance(value, (dt.date, dt.time))` | `value.isoformat()` |
| `isinstance(value, Decimal)` | `str(value)` |
| `value is None` hoặc `isinstance(value, (bool, int, float, str, dict))` | Trả về nguyên `value` |
| Kiểu đối tượng khác | `str(value)` |
