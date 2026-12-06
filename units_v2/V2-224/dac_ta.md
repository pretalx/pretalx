### V2-224 `BaseCfPStep.get_prev_url`
`cfp/flow/base.py:72-75` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | đối tượng HTTP request hiện tại |
| `self.get_prev_applicable(request)` | trạng thái `self` | `BaseCfPStep \| None` | trả về bước trước khả dụng (`prev` truthy có phương thức `get_step_url`) hoặc `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.get_prev_applicable(request)` trả về đối tượng `prev` truthy | Gọi và trả về `prev.get_step_url(request, query={"draft": False})` |
| `self.get_prev_applicable(request)` trả về `None` / falsy | Trả về `None` |
