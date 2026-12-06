# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-102` (`FormFlowStep.get_form`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/flow/base.py`

Dưới đây là đặc tả Input / Output của unit `FormFlowStep.get_form` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-102 `FormFlowStep.get_form`
`cfp/flow/base.py:157-178` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `from_storage` | tham số | bool | `False` (mặc định), `True` |
| `self.request.method` | thuộc tính `self` | str | `"GET"`, `"POST"` (hoặc phương thức khác `"GET"`) |
| `self.request.POST` | thuộc tính `self` | dict | dữ liệu POST của request |
| `self.request.FILES` | thuộc tính `self` | dict | tập file tải lên hiện tại (có hàm `.copy()`) |
| `self.get_files()` | phương thức `self` | dict \| None | `None`, `{}` hoặc dict `{field_name: file}` đã lưu trong session |
| `self.get_form_data()` | phương thức `self` | dict \| None | `None`, `{}` hoặc dict dữ liệu form đã lưu |
| `self.get_form_initial()` | phương thức `self` | dict | dữ liệu khởi tạo ban đầu |
| `self.get_form_kwargs()` | phương thức `self` | dict | kwargs bổ sung truyền vào `self.form_class` |
| `self._is_cleared(key)` | phương thức `self` | bool | `True` (file đã bị xóa), `False` (chưa xóa) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.method == "GET"` hoặc `from_storage=True`, và `get_form_data()` rỗng/None | Khởi tạo `form_class(data=None, initial=get_form_initial(), files=None, **kwargs)`, gọi `_annotate_stored_filenames(form, stored_files)` và trả về `form` |
| `request.method == "GET"` hoặc `from_storage=True`, và `get_form_data()` có dữ liệu | Khởi tạo `form_class(data=data, initial={}, files=stored_files, **kwargs)`, gọi `_annotate_stored_filenames(form, stored_files)` và trả về `form` |
| `request.method != "GET"` và `from_storage=False` | Sao chép `request.FILES`, gộp các cặp `(key, value)` từ `stored_files` nếu `key not in files` và `not _is_cleared(key)`, khởi tạo `form_class(data=request.POST, files=files, **kwargs)`, gọi `_annotate_stored_filenames(form, stored_files)` và trả về `form` |
