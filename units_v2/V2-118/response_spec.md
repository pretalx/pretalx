# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-118` (`LanguageWidgetMixin.optgroups`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/widgets.py`

Dưới đây là đặc tả Input / Output của unit `LanguageWidgetMixin.optgroups` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-118 `LanguageWidgetMixin.optgroups`
`orga/forms/widgets.py:68-91` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.choices` | thuộc tính `self` | `iterable[tuple[str, str]]` | rỗng `[]`; chỉ chứa ngôn ngữ `official=True`; chỉ chứa ngôn ngữ `official=False` (hoặc không có `"official"`); chứa cả hai loại; mã ngôn ngữ không có trong `settings.LANGUAGES_INFORMATION` |
| `name` | tham số | `str` | tên trường HTML truyền cho `self.create_option` |
| `value` | tham số | `collection[str]` | tập/danh sách giá trị đang được chọn (rỗng hoặc chứa `str(option_value)`) |
| `attrs` | tham số | `dict \| None` | thuộc tính HTML tùy chọn truyền cho `self.create_option` (mặc định `None`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.choices` rỗng | `[]` |
| Chỉ có ngôn ngữ chính thức (`official=True`) | `[(str(self.official_group_label), [...], 0)]` |
| Chỉ có ngôn ngữ cộng đồng (`official=False` / thiếu khóa) | `[(str(self.community_label), [...], 0)]` |
| Có cả hai loại ngôn ngữ | `[(str(self.official_group_label), [...], 0), (str(self.community_label), [...], 1)]`, mỗi phần tử được tạo qua `self.create_option` với `selected=(str(option_value) in value)` và `index` tăng dần |
| `option_value` không tồn tại trong `settings.LANGUAGES_INFORMATION` | Ném `KeyError` |
