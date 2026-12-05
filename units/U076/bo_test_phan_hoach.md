# U076 · `update_check` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/update_check.py` (dòng 65–118)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U076_update_check.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → gs.settings.update_check_enabled | P1: True | P2: False → không làm gì | không có biên số – chỉ phân hoạch |
| update_check_id | P1: đã có; P2: rỗng → sinh uuid4().hex | - | không có biên số – chỉ phân hoạch |
| sys.argv | P1: không có runserver/devserver | P2: có → kết quả {'error':'development'} | không có biên số – chỉ phân hoạch |
| urllib3.request | P1: trả response | P2: HTTPError → {'error':'unavailable'} | không có biên số – chỉ phân hoạch |
| Input [self] → response.status | P1: 200 | P2: khác 200 → {'error':'http_error'} | 199, 200, 201 |
| Input [self] → rdata (JSON) | P1: version.updatable False và mọi plugin False; P2: có cái updatable True | P3: thiếu khóa 'version'/'plugins' | không có biên số – chỉ phân hoạch |
| Input [self] → rdata so với update_check_result cũ | P1: khác → gửi email (khi có update); P2: giống → không gửi lại | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U076-BB-01 | gs.settings.update_check_enabled: P1; update_check_id: P1; sys.argv: P1; urllib3.request: P1; response.status: P1; rdata (JSON): P1; rdata so với update_check_result cũ: P1 | enabled=True, update_check_id='abc'; sys.argv=['celery','worker']; 2 event (1 public); 1 plugin 'pretalx_pages' v1.0; mock urllib3.request → status 200, rdata={'version':{'updatable':False},'plugins':{}} (khác kết quả cũ); freeze now | update_check() | request gọi POST 'https://pretalx.com/.update_check/' timeout=30, retries=False, json có id='abc', version, python_version, database, events={'total':2,'public':1}, plugins=[{'name':'pretalx_pages','version':'1.0'}]; update_check_last=now; update_check_result_warning=False; update_check_result=rdata; không gửi email | Đúng như kết quả mong đợi | Pass |
| U076-BB-02 | gs.settings.update_check_enabled: P1; update_check_id: P2; sys.argv: P1; urllib3.request: P1; response.status: P1; rdata (JSON): P2; rdata so với update_check_result cũ: P1 | enabled=True, update_check_id rỗng; response 200 rdata={'version':{'updatable':True},'plugins':{}}; kết quả cũ khác; mock send_update_notification_email | update_check() | update_check_id được đặt chuỗi hex 32 ký tự và payload['id'] bằng giá trị đó; update_check_result_warning=True; send_update_notification_email gọi 1 lần; update_check_result=rdata | Đúng như kết quả mong đợi | Pass |
| U076-BB-03 | gs.settings.update_check_enabled: P1; update_check_id: P1; rdata (JSON): P2; rdata so với update_check_result cũ: P2 | rdata={'version':{'updatable':False},'plugins':{'p':{'updatable':True}}} và bằng update_check_result cũ; status 200 | update_check() | update_check_result_warning=True; không gửi email lại | Đúng như kết quả mong đợi | Pass |
| U076-BB-04 | gs.settings.update_check_enabled: P2 | GlobalSettings update_check_enabled=False; mock urllib3.request | update_check() | Trả về None; urllib3.request không gọi; settings không đổi | Đúng như kết quả mong đợi | Pass |
| U076-BB-05 | sys.argv: P2 | enabled=True; sys.argv=['manage.py','runserver']; freeze now | update_check() | update_check_last=now; update_check_result=={'error':'development'}; không gửi request | Đúng như kết quả mong đợi | Pass |
| U076-BB-06 | urllib3.request: P2 | mock urllib3.request ném urllib3.exceptions.HTTPError | update_check() | update_check_last=now; update_check_result=={'error':'unavailable'} | Đúng như kết quả mong đợi | Pass |
| U076-BB-07 | response.status: P2 | response.status=500 | update_check() | update_check_last=now; update_check_result=={'error':'http_error'} | Đúng như kết quả mong đợi | Pass |
| U076-BB-08 | rdata (JSON): P3 | status 200, rdata={'version':{'updatable':False}} (thiếu 'plugins') | update_check() | Mong đợi ghi kết quả lỗi định dạng; thực tế KeyError 'plugins' lan ra, update_check_last đã ghi nhưng result không cập nhật [NGHI LỖI: không kiểm tra cấu trúc phản hồi] | XFAIL (NGHI LỖI: update_check không kiểm tra cấu trúc phản hồi (KeyError 'plugins')) | XFAIL |
