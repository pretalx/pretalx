# U089 · `EventMiddleware._handle_domain` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/middleware/event.py` (dòng 186–228)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U089_EventMiddleware__handle_domain.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| url.url_name / request.path | P1: url_name ∈ ANY_DOMAIN_ALLOWED (robots.txt, redirect, event.css, widget.script, widget.script.legacy); P2: path bắt đầu /api/; P3: còn lại | - | không có biên số – chỉ phân hoạch |
| request.host/request.port so với SITE_NETLOC | P1: trùng host & port (domain mặc định); P2: khác host; P3: cùng host khác port | - | port: '' (mặc định), '8443' (lệch) |
| settings.DEBUG | P1: False; P2: True (coi như domain mặc định) | - | không có biên số – chỉ phân hoạch |
| request.host ∈ LOCAL_HOST_NAMES | P1: testserver/localhost/127.0.0.1; P2: khác | - | không có biên số – chỉ phân hoạch |
| request.event | P1: có -> uỷ quyền _handle_event_domain; P2: None | - | không có biên số – chỉ phân hoạch |
| request.path bắt đầu '/orga' | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| events_for_custom_domain(...) | P1: có event công khai; P2: có event nhưng không công khai | P3: rỗng -> DisallowedHost | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U089-BB-01 | url.url_name / request.path: P1; request.host/request.port so với SITE_NETLOC: P2 | SITE_URL=https://pretalx.example.com, DEBUG=False | Host 'unknown.org', GET /robots.txt | Trả None ngay; request.uses_custom_domain không bị đổi (vẫn False) | Đúng như kết quả mong đợi | Pass |
| U089-BB-02 | url.url_name / request.path: P2; request.host/request.port so với SITE_NETLOC: P2 | DEBUG=False | Host 'unknown.org', GET /api/events/ | Trả None ngay; request.uses_custom_domain vẫn False | Đúng như kết quả mong đợi | Pass |
| U089-BB-03 | url.url_name / request.path: P3; request.host/request.port so với SITE_NETLOC: P2; settings.DEBUG: P2; request.host ∈ LOCAL_HOST_NAMES: P1; request.event: P2 | DEBUG=True; request.event=None | Host 'localhost:8000', GET / | request.uses_custom_domain=False (DEBUG và host cục bộ đều coi như domain mặc định); trả None | Đúng như kết quả mong đợi | Pass |
| U089-BB-04 | url.url_name / request.path: P3; request.host/request.port so với SITE_NETLOC: P1; settings.DEBUG: P1; request.host ∈ LOCAL_HOST_NAMES: P2; request.event: P1; request.path bắt đầu '/orga': P2 | DEBUG=False; event 'democon' có custom_domain='https://talks.democon.org' | Host 'pretalx.example.com', GET /democon/ | request.uses_custom_domain=False; trả redirect 302 tới 'https://talks.democon.org/democon/' (kết quả _handle_event_domain) | Đúng như kết quả mong đợi | Pass |
| U089-BB-05 | url.url_name / request.path: P3; request.host/request.port so với SITE_NETLOC: P3; settings.DEBUG: P1; request.host ∈ LOCAL_HOST_NAMES: P2; request.event: P1; request.path bắt đầu '/orga': P2 | DEBUG=False; event 'democon' có custom_domain='https://pretalx.example.com:8443' | Host 'pretalx.example.com:8443', GET /democon/ | request.uses_custom_domain=True; event đúng domain & port -> trả None | Đúng như kết quả mong đợi | Pass |
| U089-BB-06 | url.url_name / request.path: P3; request.host/request.port so với SITE_NETLOC: P2; settings.DEBUG: P1; request.host ∈ LOCAL_HOST_NAMES: P2; request.event: P2; request.path bắt đầu '/orga': P1 | DEBUG=False | Host 'talks.democon.org', GET /orga/me/?x=1 | request.uses_custom_domain=True; trả redirect 302 tới 'https://pretalx.example.com/orga/me/?x=1' | Đúng như kết quả mong đợi | Pass |
| U089-BB-07 | url.url_name / request.path: P3; request.host/request.port so với SITE_NETLOC: P2; settings.DEBUG: P1; request.host ∈ LOCAL_HOST_NAMES: P2; request.event: P2; request.path bắt đầu '/orga': P2; events_for_custom_domain(...): P1 | DEBUG=False; 2 event dùng custom domain 'talks.democon.org', 1 event is_public=True | Host 'talks.democon.org', GET / | request.custom_domain_events = queryset event; trả redirect tới public_event.urls.base.full() | Đúng như kết quả mong đợi | Pass |
| U089-BB-08 | url.url_name / request.path: P3; request.host/request.port so với SITE_NETLOC: P2; settings.DEBUG: P1; request.host ∈ LOCAL_HOST_NAMES: P2; request.event: P2; request.path bắt đầu '/orga': P2; events_for_custom_domain(...): P2 | DEBUG=False; event dùng custom domain 'talks.democon.org' nhưng is_public=False | Host 'talks.democon.org', GET / | Trả None; request.custom_domain_events được gán | Đúng như kết quả mong đợi | Pass |
| U089-BB-09 | url.url_name / request.path: P3; request.host/request.port so với SITE_NETLOC: P2; settings.DEBUG: P1; request.host ∈ LOCAL_HOST_NAMES: P2; request.event: P2; request.path bắt đầu '/orga': P2; events_for_custom_domain(...): P3 | DEBUG=False; không có event nào cho domain | Host 'unknown.org', GET / | request.uses_custom_domain=True; ném DisallowedHost với thông điệp 'Unknown host: unknown.org' | Đúng như kết quả mong đợi | Pass |
