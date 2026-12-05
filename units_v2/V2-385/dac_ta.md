### V2-385 `SubmissionInfoForm.clean_tags`
`submission/interfaces/forms/submission.py:192-196` · phương thức · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.cleaned_data["tags"]` | thuộc tính `self` | `iterable \| None` (hoặc thiếu khóa) | thiếu khóa / `None` / rỗng; có ≥ 1 tag |
| `self.instance._state.adding` | thuộc tính `self` | `bool` | `True` (đề xuất mới chưa lưu DB); `False` (đề xuất đã tồn tại trong DB) |
| `self.instance.tags.filter(is_public=False)` | thuộc tính `self` | `iterable` | rỗng hoặc có ≥ 1 tag nội bộ (chỉ truy vấn khi `adding=False`) |

**Output**: `set`

| Điều kiện | Kết quả |
|---|---|
| `self.instance._state.adding` là `True` | Trả về `set(self.cleaned_data.get("tags") or ())`, không gọi `self.instance.tags.filter(...)` |
| `self.instance._state.adding` là `False` | Trả về hợp (`\|`) của `set(self.cleaned_data.get("tags") or ())` và `set(self.instance.tags.filter(is_public=False))` |
