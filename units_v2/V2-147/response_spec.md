# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-147` (`GroupedSelectMultiple.optgroups`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/widgets.py`

Dưới đây là đặc tả Input / Output của unit `GroupedSelectMultiple.optgroups` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-147 `GroupedSelectMultiple.optgroups`
`common/forms/widgets.py:360-391` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số | `str` | tên trường HTML |
| `value` | tham số | `list[str]` / container | tập giá trị dạng chuỗi đang được chọn |
| `attrs` | tham số | `dict \| None` | thuộc tính HTML bổ sung (mặc định `None`) |
| `self.choices` | thuộc tính `self` | iterable `(choice_value, option_label)` | rỗng; `choice_value=None`; `choice_value` không có `.instance`; `choice_value` có `.instance` |
| `self.group_by` | thuộc tính `self` | callable `(instance) -> tuple \| None` | trả về `None` hoặc tuple có `group[0]` là tên nhóm |
| `self.allow_multiple_selected` | thuộc tính `self` | `bool` | `True` (cho chọn nhiều) / `False` (chỉ chọn tối đa 1 mục khớp đầu tiên) |
| `self.create_option` | phương thức `self` | callable | tạo dict mô tả 1 tùy chọn với `(name, option_value, option_label, selected, group_index, subindex, attrs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.choices` rỗng | Trả về `[]` |
| Các lựa chọn liên tiếp có cùng `group` | Gom vào cùng một phần tử `(group_name, subgroup, group_index)` với `subindex` tăng dần `0, 1, ...` |
| Gặp `group != current_group` | Tạo nhóm mới, tăng `group_index` (bắt đầu từ `0`), `group_name = group[0]` nếu `group is not None` ngược lại `None` |
| `choice_value is None` | Quy đổi `option_value = ""`, `group = None`, `group_name = None` |
| `allow_multiple_selected = False` và nhiều mục khớp `value` | Chỉ mục khớp đầu tiên có `selected=True`, các mục khớp sau có `selected=False` |
| `allow_multiple_selected = True` và nhiều mục khớp `value` | Mọi mục khớp `str(option_value) in value` đều có `selected=True` |
