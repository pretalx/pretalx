# V2-209 · `api_exception_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/exceptions.py` (dòng 13–17)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_209_api_exception_handler.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `exc` | P1: thuộc `exceptions.APIException` (ví dụ `ValidationError`, `PermissionDenied`); P2: ngoại lệ không thuộc `APIException` (ví dụ `ValueError`, `Http404`) | — | không có biên số – chỉ phân hoạch |
| `context` | P1: `dict` ngữ cảnh DRF (`{}` hoặc chứa `view`/`request`) | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-209-BB-01 | exc: P1; context: P1 | Theo dõi `logger.debug` | `api_exception_handler(exceptions.PermissionDenied("Forbidden"), {})` | Ghi `logger.debug` với `status_code=403` và JSON của `detail`; trả về DRF `Response` mã 403 | Đúng như kết quả mong đợi | Pass |
| V2-209-BB-02 | exc: P1 (detail dạng dict); context: P1 | Theo dõi `logger.debug` | `api_exception_handler(exceptions.ValidationError({"name": ["Required"]}), {"view": None})` | Ghi `logger.debug` với `status_code=400` và JSON dict `detail`; trả về DRF `Response` mã 400 | Đúng như kết quả mong đợi | Pass |
| V2-209-BB-03 | exc: P2; context: P1 | Theo dõi `logger.debug` | `api_exception_handler(ValueError("boom"), {})` | Không gọi `logger.debug`; trả về `None` từ `exception_handler` | Đúng như kết quả mong đợi | Pass |
