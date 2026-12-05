# U118 · `RejectInvalidInputMiddleware.process_request` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/middleware/security.py` (dòng 31–52)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U118_RejectInvalidInputMiddleware_process_request.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U118-BB-09 | Biên | QUERY_STRING: '%00' | - | GET /?q=%00 | Ném BadRequest('Invalid characters in input.') | Đúng như kết quả mong đợi | Pass |
| U118-BB-10 | Cận biên | QUERY_STRING: '%0', '%01' | - | GET /?q=%0 và GET /?q=%01 | Trả None cả hai | Đúng như kết quả mong đợi | Pass |
