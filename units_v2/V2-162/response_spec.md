# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-162` (`conditional_cache_page`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/cache.py`

Dưới đây là đặc tả Input / Output của unit `conditional_cache_page` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-162 `conditional_cache_page`
`common/views/cache.py:27-68` · hàm decorator · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `timeout` | tham số | `int \| float \| None` | thời gian cache (truyền tiếp cho `etag_cache_page`) |
| `cache`, `key_prefix`, `server_timeout`, `headers` | tham số từ khóa | `Any` | tùy chọn cache (mặc định `None`), truyền tiếp cho `etag_cache_page` |
| `condition` | tham số từ khóa | `Callable \| None` | `None` (luôn cache khi `GET`); hàm `(request, *args, **kwargs) -> bool` trả về `True` hoặc `False` |
| `func` | tham số của `decorator` | `Callable` | hàm view gốc |
| `request`, `*args`, `**kwargs` | tham số của `wrapper` | `HttpRequest`, `Any` | `request.method == "GET"` hoặc phương thức HTTP khác (`"POST"`, `"PUT"`, `"DELETE"`, ...) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.method != "GET"` | Bỏ qua cache, gọi trực tiếp `func(request, *args, **kwargs)` và trả về kết quả |
| `request.method == "GET"` và `condition` khác `None` và `condition(request, *args, **kwargs)` falsy | Bỏ qua cache, gọi trực tiếp `func(request, *args, **kwargs)` và trả về kết quả |
| `request.method == "GET"` và (`condition is None` hoặc `condition(...)` truthy) | Gọi `etag_cache_page(timeout, cache_alias=cache, key_prefix=key_prefix, server_timeout=server_timeout, request=request, request_args=args, request_kwargs=kwargs, handler=func, headers=headers)` và trả về kết quả |
