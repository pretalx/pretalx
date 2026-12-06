### V2-044 `CfPFlow.get_config`
`cfp/flow/flow.py:67-80` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | `str \| dict \| Any` | chuỗi JSON hợp lệ (biểu diễn dict hoặc không phải dict); chuỗi rỗng `""`; chuỗi JSON lỗi cú pháp; `dict` có `steps` là `dict` (0, 1, nhiều phần tử) hoặc `steps` không phải `dict` hoặc thiếu `steps`; kiểu khác (`None`, `list`, `int`) |
| `json_compat` | tham số | `bool` | `False` (mặc định), `True` |
| `self._get_step_config_from_data` | trạng thái `self` | `Callable` | hàm chuyển đổi cấu hình từng step từ giá trị đầu vào |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `data` là chuỗi JSON không hợp lệ | Ném `json.JSONDecodeError` |
| `data` (sau khi parse nếu là chuỗi không rỗng) không phải `dict` | Trả về `{}` |
| `data` là `dict`, `steps` là `dict` | Trả về `{"steps": {k: self._get_step_config_from_data(v), ...}}` (chạy qua `json_roundtrip` nếu `json_compat=True`) |
| `data` là `dict`, `steps` không phải `dict` hoặc thiếu | Trả về `{"steps": {}}` (chạy qua `json_roundtrip` nếu `json_compat=True`) |
