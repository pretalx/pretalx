# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-135` (`get_api_version_from_request`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/versions.py`

Dưới đây là đặc tả Input / Output của unit `get_api_version_from_request` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-135 `get_api_version_from_request`
`api/versions.py:54-67` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.headers.get("pretalx-version")` | thuộc tính tham số `request` | `str \| None` | Phiên bản được hỗ trợ (`"v1"`, `"v2"`, `"v-next"`); rỗng/`None` (fallback sang `request.auth.version` rồi `CURRENT_VERSION="v2"`); phiên bản không hỗ trợ (`"LEGACY"`, `"v99"`, ...) |
| `request.auth` | thuộc tính tham số `request` | `Token \| None` | `None`; đối tượng có `version` rỗng/`None` (và phương thức `save(update_fields=["version"])`); đối tượng có `version` đã gán (hợp lệ hoặc không hỗ trợ) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `api_version` xác định được không hợp lệ (`get_unsupported_version_message(api_version)` khác `None`) | Ném `rest_framework.exceptions.APIException(message)` |
| `api_version` hợp lệ và `request.auth` tồn tại với `request.auth.version` rỗng/`None` | Gán `request.auth.version = api_version`, gọi `request.auth.save(update_fields=["version"])`, trả về `api_version` |
| `api_version` hợp lệ và `request.auth` là `None` hoặc `request.auth.version` đã có giá trị | Không gọi `save()`, trả về `api_version` |
