# U089 · `EventMiddleware._handle_domain` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/middleware/event.py` (dòng 186–228)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U089_EventMiddleware__handle_domain.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U089-BB-10 | Biên | request.port: '' (trùng port mặc định của SITE_NETLOC) | DEBUG=False; SITE_NETLOC='pretalx.example.com'; request.event=None | Host 'pretalx.example.com', GET / | request.uses_custom_domain=False; trả None | Đúng như kết quả mong đợi | Pass |
| U089-BB-11 | Cận biên | request.port: '8443' (lệch port) | DEBUG=False; không có event nào gắn domain này | Host 'pretalx.example.com:8443', GET / | request.uses_custom_domain=True; ném DisallowedHost('Unknown host: pretalx.example.com:8443') | Đúng như kết quả mong đợi | Pass |
