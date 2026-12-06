### V2-203 `ScheduleMixin.dispatch`
`agenda/views/schedule.py:79-91` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | có `request.GET` (có hoặc không có tham số `"version"`) và `request.resolver_match.url_name` |
| `*args`, `**kwargs` | tham số | `tuple`, `dict` | tham số URL truyền cho `reverse` hoặc `super().dispatch` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.GET.get("version")` khác rỗng và `reverse(...)` thành công | Trả về `HttpResponsePermanentRedirect(target)` (HTTP 301) tới URL có `version` |
| `request.GET.get("version")` khác rỗng nhưng `reverse(...)` ném `NoReverseMatch` | Ném `Http404` |
| `request.GET.get("version")` không có hoặc rỗng (`None` / `""`) | Ủy quyền và trả về kết quả từ `super().dispatch(request, *args, **kwargs)` |
