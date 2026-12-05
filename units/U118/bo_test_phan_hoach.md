# U118 · `RejectInvalidInputMiddleware.process_request` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/security.py` (dòng 31–52)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U118_RejectInvalidInputMiddleware_process_request.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.path | P1: không chứa '\x00' | P2: chứa '\x00' | không có biên số – chỉ phân hoạch |
| QUERY_STRING | P1: không chứa '\x00'/'%00' (kể cả '%0', '%01') | P2: chứa '%00'; P3: chứa '\x00' thô | không có biên số – chỉ phân hoạch |
| request.method | P1: POST (kiểm tra body); P2: GET/PUT/PATCH (không kiểm tra body) | - | không có biên số – chỉ phân hoạch |
| request.content_type | P1: application/x-www-form-urlencoded; P2: multipart/form-data (bỏ qua) | - | không có biên số – chỉ phân hoạch |
| request.POST (khoá/giá trị) | P1: không có '\x00' | P2: giá trị chứa '\x00'; P3: khoá chứa '\x00' | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U118-BB-01 | request.path: P1; QUERY_STRING: P1; request.method: P2 | - | GET /democon/?q=abc | Trả None (cho đi tiếp) | Đúng như kết quả mong đợi | Pass |
| U118-BB-02 | request.path: P1; QUERY_STRING: P1; request.method: P1; request.content_type: P1; request.POST (khoá/giá trị): P1 | content_type application/x-www-form-urlencoded | POST /democon/ data {'name': 'abc', 'tags': ['a','b']} | Trả None | Đúng như kết quả mong đợi | Pass |
| U118-BB-03 | request.path: P1; QUERY_STRING: P1; request.method: P1; request.content_type: P2 | content_type multipart/form-data | POST multipart {'name': 'a\x00b'} | Trả None (multipart không bị kiểm tra body) | Đúng như kết quả mong đợi | Pass |
| U118-BB-04 | request.path: P2; QUERY_STRING: P1; request.method: P2 | - | GET path '/democon/\x00/' | Ném BadRequest('Invalid characters in input.') | Đúng như kết quả mong đợi | Pass |
| U118-BB-05 | request.path: P1; QUERY_STRING: P2; request.method: P2 | - | GET /democon/?a=1&b=x%00y | Ném BadRequest('Invalid characters in input.') | Đúng như kết quả mong đợi | Pass |
| U118-BB-06 | request.path: P1; QUERY_STRING: P3; request.method: P2 | - | RequestFactory GET với META QUERY_STRING='q=a\x00b' | Ném BadRequest('Invalid characters in input.') | Đúng như kết quả mong đợi | Pass |
| U118-BB-07 | request.path: P1; QUERY_STRING: P1; request.method: P1; request.content_type: P1; request.POST (khoá/giá trị): P2 | content_type urlencoded | POST data {'name': 'a\x00b'} | Ném BadRequest('Invalid characters in input.') | Đúng như kết quả mong đợi | Pass |
| U118-BB-08 | request.path: P1; QUERY_STRING: P1; request.method: P1; request.content_type: P1; request.POST (khoá/giá trị): P3 | content_type urlencoded | POST data {'na\x00me': 'x'} | Ném BadRequest('Invalid characters in input.') | Đúng như kết quả mong đợi | Pass |
