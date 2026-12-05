# V2-135 · `get_api_version_from_request` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/versions.py` (dòng 54–67)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_135_get_api_version_from_request.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.headers.get("pretalx-version")``, ``request.auth``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.headers.get("pretalx-version")` | P1: phiên bản hợp lệ (`"v1"`, `"v2"`, `"v-next"`); P2: vắng/rỗng (`None`/`""` → fallback) | P3: phiên bản đã gỡ (`"LEGACY"`) hoặc không hỗ trợ (`"v99"`) → `APIException` | không có biên số – chỉ phân hoạch |
| `request.auth` | P1: `None`; P2: có `auth` với `version=""`/`None` (tự động lưu `version`); P3: có `auth` với `version` hợp lệ đã đặt sẵn (không lưu lại) | P4: có `auth` với `version` không hỗ trợ (khi không có header) → `APIException` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-135-BB-01 | `header`: P1 (`"v1"`); `auth`: P1 (`None`) | `headers={"pretalx-version": "v1"}`, `auth=None` | `get_api_version_from_request(request)` | Trả về `"v1"` | Đúng như kết quả mong đợi | Pass |
| V2-135-BB-02 | `header`: P2 (`None`); `auth`: P3 (`version="v1"`) | `headers={}`, `auth.version="v1"` | `get_api_version_from_request(request)` | Trả về `"v1"`, KHÔNG gọi `auth.save()` | Đúng như kết quả mong đợi | Pass |
| V2-135-BB-03 | `header`: P2 (`None`); `auth`: P1 (`None`) | `headers={}`, `auth=None` | `get_api_version_from_request(request)` | Trả về `CURRENT_VERSION` (`"v2"`) | Đúng như kết quả mong đợi | Pass |
| V2-135-BB-04 | `header`: P2 (`None`); `auth`: P2 (`version=None`) | `headers={}`, `auth.version=None` | `get_api_version_from_request(request)` | Trả về `"v2"`, gán `auth.version="v2"`, gọi `auth.save(update_fields=["version"])` | Đúng như kết quả mong đợi | Pass |
| V2-135-BB-05 | `header`: P1 (`"v-next"`); `auth`: P3 (`version="v1"`) | `headers={"pretalx-version": "v-next"}`, `auth.version="v1"` | `get_api_version_from_request(request)` | Ưu tiên header, trả về `"v-next"`, KHÔNG gọi `auth.save()` | Đúng như kết quả mong đợi | Pass |
| V2-135-BB-06 | `header`: P3 (`"LEGACY"`, Invalid); `auth`: P1 | `headers={"pretalx-version": "LEGACY"}`, `auth=None` | `get_api_version_from_request(request)` | Ném `APIException` chứa thông báo `"API version LEGACY has been removed"` | Đúng như kết quả mong đợi | Pass |
| V2-135-BB-07 | `header`: P2; `auth`: P4 (`version="v99"`, Invalid) | `headers={}`, `auth.version="v99"` | `get_api_version_from_request(request)` | Ném `APIException` chứa `"Unsupported version: v99"` | Đúng như kết quả mong đợi | Pass |
