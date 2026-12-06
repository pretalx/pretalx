# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-196` (`SubmissionInfoForm.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/interfaces/forms/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionInfoForm.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-196 `SubmissionInfoForm.save`
`submission/interfaces/forms/submission.py:198-206` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `commit` | tham số | bool | `True` (mặc định) hoặc `False` |
| `**kwargs` | tham số | dict | tham số phụ truyền tiếp cho `super().save(commit=commit, **kwargs)` |
| `self.default_values` | thuộc tính `self` | dict | ánh xạ `{key: value}` gán lên `self.instance` trước khi lưu (rỗng `{}` hoặc có ≥ 1 cặp) |
| `self.cleaned_data` | thuộc tính `self` | dict | có chứa khóa `"image"` hoặc không chứa khóa `"image"` |
| `self.instance` | thuộc tính `self` | object | đối tượng model hỗ trợ `setattr` và `.process_image("image")` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `commit=True` và `"image" in self.cleaned_data` | Gán mọi `(key, value)` trong `self.default_values` lên `self.instance`, gọi `super().save(commit=True, **kwargs)`, gọi `self.instance.process_image("image")`, trả về `result` |
| `commit=False` hoặc `"image" not in self.cleaned_data` | Gán mọi `(key, value)` trong `self.default_values` lên `self.instance`, gọi `super().save(commit=commit, **kwargs)`, KHÔNG gọi `process_image`, trả về `result` |
