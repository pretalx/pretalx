# U034 · `etag_cache_page` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/cache.py` (dòng 87–137)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U034_etag_cache_page.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U034-BB-08 | Biên | server_timeout: 0 | timeout=60; cache rỗng | server_timeout=0 | server_timeout lấy = 60 (0 là falsy); cache.set etag với timeout=60 | Đúng như kết quả mong đợi | Pass |
| U034-BB-09 | Biên | timeout: 0 | cache rỗng | timeout=0 | Cache-Control chứa max-age=0 | Đúng như kết quả mong đợi | Pass |
| U034-BB-10 | Cận biên | server_timeout: 1 | timeout=60; cache rỗng | server_timeout=1 | cache.set etag với timeout=1; Cache-Control client vẫn max-age=60 [NGHI LỖI: cache_page(server_timeout) đặt max-age=1 trước, patch_response_headers giữ giá trị nhỏ hơn nên client nhận max-age=1 thay vì 60] | XFAIL (NGHI LỖI: cache_page(server_timeout) đặt max-age=1 trước, patch_response_headers giữ giá trị nhỏ hơn nên client nhận max-age=1 thay vì timeout=60 như docstring mô tả) | XFAIL |
| U034-BB-11 | Cận biên | timeout: 1 | cache rỗng | timeout=1, server_timeout=None | Cache-Control chứa max-age=1; cache.set etag với timeout=1 | Đúng như kết quả mong đợi | Pass |
| U034-BB-12 | Cận biên | should_cache: status 304 (cạnh 200/304) | cache rỗng; handler trả 304 | timeout=60; GET | should_cache=True; ETag được gán và lưu vào cache | Đúng như kết quả mong đợi | Pass |
