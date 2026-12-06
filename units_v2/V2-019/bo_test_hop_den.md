# Kiểm thử Hộp đen hợp nhất — V2-019 (`EventMiddleware.__call__`)

- **File nguồn:** `src/pretalx/common/middleware/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_019_EventMiddleware___call.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Host (X-Forwarded-Host/Host/SERVER_NAME) | P1: Host 'domain'; P2: 'domain:port'; P3: X-Forwarded-Host khi USE_X_FORWARDED_HOST=True | — |
| Request.path_info resolve | P1: resolve được | P2: Resolver404 (đường dẫn không tồn tại) |
| Url.namespaces | P1: agenda/cfp công khai; P2: orga; P3: plugins/<tên>; P4: api (path /api/) | — |
| Request.event (slug trong URL) | P1: có event; P2: không có slug event | P3: slug không tồn tại -> Http404 |
| Kết quả _handle_domain | P1: None (đi tiếp); P2: response redirect (trả ngay) | P3: ném Http404/DisallowedHost |
| Plugin trong URL | P1: plugin có trong event.plugin_list; P2: plugin visible=False | P3: plugin visible không bật cho event -> Http404 |
| Is_exempt (CORS) | P1: agenda url_name export/event.css/widget.messages; P2: path /api/; P3: không exempt | — |
| Access-Control-Allow-Origin trong response | P1: chưa có -> đặt '*'; P2: đã có -> giữ nguyên | — |
| Request.user trên trang orga | P1: đã đăng nhập; P2: ẩn danh & url_name ngoài UNAUTHENTICATED_ORGA_URLS | — |
| Event.custom_domain trên trang /orga | P1: có custom_domain -> _csp_update form-action; P2: không có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-019-BB-01` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P1; is_exempt (CORS): P3 | Event 'democon' công khai, không custom_domain; Host = SITE_NETLOC; DEBUG=False | GET /democon/schedule/ (agenda, url_name không exempt) | get_response được gọi trong scope(event=democon); request.event=democon, request.organiser=democon.organiser, request.uses_custom_domain=False, request.is_orga_url=False; response KHÔNG có header Access-Control-Allow-Origin | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-02` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P3; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P1; is_exempt (CORS): P1; Access-Control-Allow-Origin trong response: P1 | settings.USE_X_FORWARDED_HOST=True; Event 'democon' công khai có lịch đã phát hành, không custom_domain | GET /democon/schedule/export/schedule.json (url_name 'export'); Headers Host='internal', X-Forwarded-Host='pretalx.example.com' | request.host='pretalx.example.com' (lấy từ X-Forwarded-Host); get_response được gọi; response có header Access-Control-Allow-Origin='*' | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-03` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P2; request.path_info resolve: P1; url.namespaces: P4; request.event (slug trong URL): P2; kết quả _handle_domain: P1; is_exempt (CORS): P2; Access-Control-Allow-Origin trong response: P2 | View API (mock) trả response đã có Access-Control-Allow-Origin='https://a.org' | GET /api/events/ với Host 'pretalx.example.com:8080' | request.host='pretalx.example.com', request.port='8080'; _handle_domain trả None (path /api/); get_response được gọi không trong scope event; header Access-Control-Allow-Origin giữ nguyên 'https://a.org' | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-04` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P2; request.event (slug trong URL): P1; kết quả _handle_domain: P1; request.user trên trang orga: P1; event.custom_domain trên trang /orga: P1 | user orga đã đăng nhập; event 'democon' có custom_domain='https://talks.democon.org'; request trên domain mặc định | GET /orga/event/democon/ | request.is_orga_url=True; get_response được gọi; response._csp_update['form-action'] == ['https://talks.democon.org/democon/'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-05` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P2; request.event (slug trong URL): P1; kết quả _handle_domain: P1; request.user trên trang orga: P2; event.custom_domain trên trang /orga: P2 | user ẩn danh; event 'democon' không có custom_domain | GET /orga/event/democon/ | Trả redirect tới trang login orga có ?next=/orga/event/democon/; get_response KHÔNG được gọi; response không có thuộc tính _csp_update | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-06` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P3; request.event (slug trong URL): P1; kết quả _handle_domain: P1; plugin trong URL: P1 | Plugin 'tests' có trong event.plugin_list của democon | GET URL namespace plugins:tests của event democon | Không 404; get_response được gọi, trả response của view plugin | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-07` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P3; request.event (slug trong URL): P1; kết quả _handle_domain: P1; plugin trong URL: P2 | Plugin có PretalxPluginMeta.visible=False, không có trong event.plugin_list | GET URL namespace plugins:<plugin> của event democon | Không 404; get_response được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-08` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P2 | Event 'democon' có custom_domain='https://talks.democon.org'; request trên domain mặc định | GET /democon/schedule/ | Trả redirect 302 tới 'https://talks.democon.org/democon/schedule/'; get_response KHÔNG được gọi; locale không được kích hoạt | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-09` | Phân hoạch | request.path_info resolve: P2 | Event slug 'democon' tồn tại; SITE_URL mặc định | GET /democon/khong-ton-tai/xyz/ | Ném Resolver404; request.event được gán = Event 'democon' (từ _attach_event_from_path) | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-10` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P3 | không có event slug 'nope' | GET /nope/ | Ném Http404 (get_object_or_404) | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-11` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P2; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P3 | DEBUG=False; event 'democon' custom_domain='https://talks.democon.org' | GET /democon/ với Host 'other.org' | Ném Http404 (event trên sai custom domain); get_response KHÔNG được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-12` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P3; request.event (slug trong URL): P1; kết quả _handle_domain: P1; plugin trong URL: P3 | Plugin 'tests' visible=True, event.plugin_list không chứa 'tests' | GET URL namespace plugins:tests của event democon | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
