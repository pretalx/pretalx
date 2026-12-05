# U299 · `UserForm._increment_rate_limit` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 348–353)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U299_UserForm__increment_rate_limit.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U299-BB-03 | Biên | ratelimit_key: P1; cache key tồn tại: P2 (biên giá trị trước=0 (chưa có)) | REMOTE_ADDR='8.8.8.8', cache trống | _increment_rate_limit() | cache['pretalx_login_8.8.8.8']==1 với timeout 300 giây | Đúng như kết quả mong đợi | Pass |
| U299-BB-04 | Cận biên | ratelimit_key: P1; cache key tồn tại: P1 (cận biên giá trị trước=1) | REMOTE_ADDR='8.8.8.8', cache key=1 | _increment_rate_limit() | cache key == 2 | Đúng như kết quả mong đợi | Pass |
