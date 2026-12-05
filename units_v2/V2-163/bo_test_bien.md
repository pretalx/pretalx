# U276 · `error_view` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/errors.py` (dòng 106–123)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U276_error_view.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U276-BB-05 | Biên | status_code: 4031 | - | error_view(4031) | Trả đúng đối tượng hàm handle_csrf_failure | Đúng như kết quả mong đợi | Pass |
| U276-BB-06 | Biên | status_code: 500 | - | error_view(500) | Trả đúng hàm handle_500 | Đúng như kết quả mong đợi | Pass |
| U276-BB-07 | Biên | status_code: 400 | - | error_view(400)(request) | Hàm trả về gọi handle_400 với exception SuspiciousOperation; response status 400 | Đúng như kết quả mong đợi | Pass |
| U276-BB-08 | Biên | status_code: 403 | - | error_view(403)(request) | Gọi handle_403(request, exception=PermissionDenied()); response status 403 | Đúng như kết quả mong đợi | Pass |
| U276-BB-09 | Biên | status_code: 404 | - | error_view(404)(request, 'x', a=1) | Gọi handle_404 với Http404 (args/kwargs bị bỏ qua); response status 404 | Đúng như kết quả mong đợi | Pass |
| U276-BB-10 | Cận biên | status_code: 4030, 4032 | - | error_view(4030), error_view(4032) | Ném KeyError [NGHI LỖI: mã không hỗ trợ ném KeyError thô thay vì lỗi có thông điệp rõ] | Đúng như kết quả mong đợi | Pass |
| U276-BB-11 | Cận biên | status_code: 499, 501 | - | error_view(499), error_view(501) | Ném KeyError | Đúng như kết quả mong đợi | Pass |
| U276-BB-12 | Cận biên | status_code: 399, 401, 402, 405 | - | error_view(399), error_view(401), error_view(402), error_view(405) | Ném KeyError | Đúng như kết quả mong đợi | Pass |
