# V2-271 · `handle_csrf_failure` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/errors.py` (dòng 100–103)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_271_handle_csrf_failure.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request | P1: request API (`path_info` bắt đầu bằng `"/api/"`) → trả về JSON 403; P2: request web thường (`path_info` không bắt đầu bằng `"/api/"`) → render trang lỗi CSRF trong ngữ cảnh event | không có (mọi đối tượng có `path_info` đều đi vào P1 hoặc P2) | không có biên số – chỉ phân hoạch |
| reason | P1: mặc định `""` (chuỗi rỗng); P2: chuỗi lý do không rỗng (ví dụ `"CSRF cookie not set."`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-271-BB-01 | request: P1; reason: P2 | Request `GET /api/events/` | `handle_csrf_failure(request, reason="Bad token")` | Trả về `JsonResponse` status 403 với body `{"detail": "CSRF Failed: Bad token"}` và `Access-Control-Allow-Origin: *` | Đúng như kết quả mong đợi | Pass |
| V2-271-BB-02 | request: P1; reason: P1 | Request `POST /api/submissions/` | `handle_csrf_failure(request)` | Trả về `JsonResponse` status 403 với body `{"detail": "CSRF Failed: "}` | Đúng như kết quả mong đợi | Pass |
| V2-271-BB-03 | request: P2; reason: P2 | Request `POST /orga/event/`, stub `_render_in_event_context` và `csrf.csrf_failure` | `handle_csrf_failure(request, reason="Missing token")` | Gọi `_render_in_event_context` thực thi `csrf.csrf_failure(request, "Missing token")` và trả về response tương ứng | Đúng như kết quả mong đợi | Pass |
| V2-271-BB-04 | request: P2; reason: P1 | Request `POST /cfp/`, stub `_render_in_event_context` và `csrf.csrf_failure` | `handle_csrf_failure(request)` | Gọi `_render_in_event_context` thực thi `csrf.csrf_failure(request, "")` và trả về response tương ứng | Đúng như kết quả mong đợi | Pass |
