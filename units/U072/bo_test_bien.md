# U072 · `SessionMiddleware.process_response` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/middleware/domains.py` (dòng 29–69)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U072_SessionMiddleware_process_response.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U072-BB-08 | Biên | response.status_code: 500 | session có dữ liệu, modified=True | response status=500 | session.save() KHÔNG được gọi; không có Set-Cookie; (Vary: Cookie nếu accessed) | Đúng như kết quả mong đợi | Pass |
| U072-BB-09 | Cận biên | response.status_code: 499 | session có dữ liệu, modified=True | response status=499 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | Pass |
| U072-BB-10 | Cận biên | response.status_code: 501 | session có dữ liệu, modified=True | response status=501 | session.save() được gọi; có Set-Cookie | Đúng như kết quả mong đợi | Pass |
