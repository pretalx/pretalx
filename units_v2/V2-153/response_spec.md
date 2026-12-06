# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-153` (`CachedFile.build_absolute_url`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/models/file.py`

Dưới đây là đặc tả Input / Output của unit `CachedFile.build_absolute_url` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-153 `CachedFile.build_absolute_url`
`common/models/file.py:59-69` · phương thức tĩnh (`@staticmethod`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `file_field` | tham số | `FieldFile` / `Any` | falsy (`None`, `""`, trường chưa gán tệp); truthy có thuộc tính `.url` hợp lệ; truthy nhưng truy cập `.url` phát sinh `AttributeError` hoặc `ValueError` |
| `request` | tham số | `HttpRequest \| None` | đối tượng request hỗ trợ `build_absolute_uri(url)`; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `file_field` falsy | `None` |
| Truy cập `file_field.url` phát sinh `AttributeError` hoặc `ValueError` | `None` |
| `request` là `None` | `None` |
| `file_field.url` hợp lệ và `request` khác `None` | `request.build_absolute_uri(file_field.url)` |
