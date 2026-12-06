# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-209` (`api_exception_handler`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/exceptions.py`

Dưới đây là đặc tả Input / Output của unit `api_exception_handler` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-209 `api_exception_handler`
`api/exceptions.py:13-17` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `exc` | tham số | `Exception` | đối tượng thuộc `rest_framework.exceptions.APIException` (có `status_code`, `detail`); ngoại lệ khác không thuộc `APIException` (như `ValueError`, `Http404`) |
| `context` | tham số | `dict` | ngữ cảnh xử lý ngoại lệ của DRF (`{"view": ..., "request": ...}` hoặc `{}`) |

**Output**: `rest_framework.response.Response` hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| `exc` là instance của `exceptions.APIException` | Ghi log `logger.debug("API Exception [%s]: %s", exc.status_code, json.dumps(exc.detail))`, sau đó trả về kết quả của `exception_handler(exc, context)` |
| `exc` không phải `exceptions.APIException` | Không ghi debug log, trả về trực tiếp kết quả của `exception_handler(exc, context)` |
