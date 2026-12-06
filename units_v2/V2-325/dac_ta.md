### V2-325 `ResetView.get_success_url`
`orga/views/auth.py:100-105` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request` | thuộc tính `self` | HttpRequest | có thuộc tính `event` khác `None` (có `event.slug`); có `event = None`; hoặc không có thuộc tính `event` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `getattr(self.request, "event", None)` truthy | Trả về `reverse("orga:event.login", kwargs={"event": self.request.event.slug})` |
| `self.request` không có `event` hoặc `event` falsy (`None`) | Trả về `reverse("orga:login")` |
