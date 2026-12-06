# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-161` (`PretalxTable.configuration_form`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/table.py`

Dưới đây là đặc tả Input / Output của unit `PretalxTable.configuration_form` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-161 `PretalxTable.configuration_form`
`common/tables/table.py:374-383` · thuộc tính (`@cached_property`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.configurable` | thuộc tính `self` | `bool` | `False` (không cho phép cấu hình cột), `True` |
| `self.default_columns` | thuộc tính `self` | `list[str] \| None` | rỗng / `None` (falsy), khác rỗng (truthy) |
| `self.available_columns` | thuộc tính `self` | `list` / collection | `len == 0` (rỗng), `len > 0` (có ít nhất 1 cột ẩn/khả dụng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.configurable` là `False` | `None` |
| `self.configurable` là `True`, nhưng `self.default_columns` falsy VÀ `len(self.available_columns) == 0` | `None` |
| `self.configurable` là `True`, và có `self.default_columns` truthy HOẶC `len(self.available_columns) > 0` | Trả về `TablePreferencesForm(table=self)` |
