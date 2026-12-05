### V2-294 `validate_event_slug_permitted`
`event/models/event.py:57-86` · hàm · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | `str` | chuỗi slug bất kỳ; có thể có `value.lower()` thuộc danh sách 19 slug bị cấm (`_global`, `__debug__`, `api`, `csp_report`, `events`, `download`, `healthcheck`, `jsi18n`, `locale`, `metrics`, `orga`, `redirect`, `relay`, `widget`, `400`, `403`, `404`, `500`, `p`) hoặc không thuộc danh sách |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value.lower()` không thuộc danh sách bị cấm | Không lỗi, trả về `None` |
| `value.lower()` thuộc danh sách bị cấm | Ném `ValidationError("Invalid event slug – this slug is reserved: {value}.", code="invalid", params={"value": value})` |
