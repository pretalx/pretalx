### V2-138 `BaseCfPStep.get_prev_applicable`
`cfp/flow/base.py:65-70` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | Đối tượng request truyền vào `previous_step.is_applicable(request)` và lời gọi đệ quy |
| `self._previous` | thuộc tính `self` (tùy chọn) | `BaseCfPStep \| None` | Không có thuộc tính `_previous` / `_previous=None`; hoặc chuỗi các bước trước đó với `is_applicable(request) -> bool` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._previous` không tồn tại hoặc là `None` | Trả về `None` |
| `self._previous` tồn tại và `self._previous.is_applicable(request)` là `True` | Trả về `self._previous` |
| `self._previous` tồn tại và `self._previous.is_applicable(request)` là `False` | Gọi đệ quy `self._previous.get_prev_applicable(request)` để trả về bước trước khả dụng gần nhất, hoặc `None` nếu không có bước nào khả dụng |
