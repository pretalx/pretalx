# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-219` (`ReviewViewSet.get_unversioned_serializer_class`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewViewSet.get_unversioned_serializer_class` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-219 `ReviewViewSet.get_unversioned_serializer_class`
`api/views/review.py:96-99` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.method` | self.request | `str` | thuộc `SAFE_METHODS` (`"GET"`, `"HEAD"`, `"OPTIONS"`); không thuộc `SAFE_METHODS` (`"POST"`, `"PUT"`, `"PATCH"`, `"DELETE"`, ...) |

**Output**: lớp serializer (`ReviewSerializer` hoặc `ReviewWriteSerializer`)

| Điều kiện | Kết quả |
|---|---|
| `self.request.method not in SAFE_METHODS` | Trả về `ReviewWriteSerializer` |
| `self.request.method in SAFE_METHODS` | Trả về `ReviewSerializer` |
