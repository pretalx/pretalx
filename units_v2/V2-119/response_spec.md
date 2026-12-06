# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-119` (`FontSelect.create_option`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/widgets.py`

Dưới đây là đặc tả Input / Output của unit `FontSelect.create_option` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-119 `FontSelect.create_option`
`orga/forms/widgets.py:130-143` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | `str \| None` | chuỗi khác rỗng thuộc `self.fonts`; chuỗi khác rỗng không thuộc `self.fonts`; chuỗi rỗng `""` hoặc `None` |
| `self.fonts` | thuộc tính `self` | `dict[str, dict]` | ánh xạ tên phông → thông tin phông (có `"sample"` khác rỗng, hoặc `"sample"` rỗng / không có khóa `"sample"`) |
| `self.default_font` | thuộc tính `self` | `str \| None` | chuỗi tên phông mặc định khác rỗng, hoặc `None` / `""` |
| `name`, `label`, `selected`, `index`, `subindex`, `attrs` | tham số | tùy chọn | các tham số chuyển tiếp tới `super().create_option(...)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` khác rỗng, `value in self.fonts`, và `self.fonts[value].get("sample")` khác rỗng | Trả về `option` với `option["attrs"]["data-font-family"] = value` và `option["attrs"]["data-font-sample"] = sample` |
| `value` khác rỗng, `value in self.fonts`, nhưng không có `"sample"` (hoặc `"sample"` rỗng) | Trả về `option` với `option["attrs"]["data-font-family"] = value`, không có `data-font-sample` |
| `value` rỗng/`None` và `self.default_font` khác rỗng | Trả về `option` với `option["attrs"]["data-font-family"] = self.default_font`, không có `data-font-sample` |
| `value` không thuộc `self.fonts`, hoặc (`not value` và `not self.default_font`) | Trả về `option` nguyên bản từ `super().create_option(...)` (không thêm thuộc tính `data-font-*`) |
