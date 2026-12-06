# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-144` (`PretalxExceptionReporter.user`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/exceptions.py`

Dưới đây là đặc tả Input / Output của unit `PretalxExceptionReporter.user` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-144 `PretalxExceptionReporter.user`
`common/exceptions.py:58-64` · thuộc tính (`@cached_property`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request` | thuộc tính `self` | `HttpRequest \| None` | `None`; đối tượng không có thuộc tính `user`; có `user=None`; có `user` với `is_anonymous=True`; có `user` đã đăng nhập (`is_anonymous=False`, có `name`, `email`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.request` là `None`, không có thuộc tính `user`, hoặc `user` falsy | Trả về `""` |
| `self.request.user.is_anonymous` là `True` | Trả về `"an anonymous user"` |
| `self.request.user.is_anonymous` là `False` | Trả về `f"{self.request.user.name} <{self.request.user.email}>"` |
