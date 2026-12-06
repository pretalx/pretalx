# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-236` (`url_info`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/context_processors.py`

Dưới đây là đặc tả Input / Output của unit `url_info` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-236 `url_info`
`common/context_processors.py:25-36` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.resolver_match` | thuộc tính `request` | `ResolverMatch \| None` | `None`; hoặc có `namespaces` giao với `{"orga", "plugins"}` (khác rỗng hoặc rỗng) |
| `request.user.is_anonymous` | thuộc tính `request.user` | bool | `False` (đã đăng nhập); `True` (ẩn danh) |
| `request.path_info` | thuộc tính `request` | str | đường dẫn resolve được thành `ResolverMatch` (có `url_name`); đường dẫn không khớp URL nào (ném `Http404`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `resolver_match` có giá trị, `namespaces` chứa `"orga"` hoặc `"plugins"`, và `not user.is_anonymous`; `resolve(path_info)` thành công | `{"url_name": <url_name>}` |
| Điều kiện `if` đúng nhưng `resolve(path_info)` ném `Http404` | `{"url_name": ""}` |
| `resolver_match` là `None`, HOẶC `namespaces` không chứa `"orga"`/`"plugins"`, HOẶC `user.is_anonymous` là `True` | `{}` |
