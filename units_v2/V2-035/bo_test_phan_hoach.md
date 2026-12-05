# U035 · `orga_events` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 23–82)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U035_orga_events.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `request.path`, `phản hồi signal nav_event`, `request.user`, `request.event`, `request.path so với nav_settings[*]['url']`, `event.custom_domain`, `quyền + event.is_public`, `request.session['child_session_<pk>']`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`request.path`, `phản hồi signal nav_event`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.path | P1: bắt đầu bằng '/orga/' | P2: không bắt đầu bằng '/orga/' (vd '/', '/orga', '/ORGA/x') | tiền tố chuỗi: '/orga' (thiếu 1 ký tự), '/orga/' (đúng mốc), '/orga/event/' (nom) |
| request.user | P1: user đã đăng nhập (is_authenticated=True) | P2: request không có thuộc tính user / user=None; P3: AnonymousUser | không có biên số – chỉ phân hoạch |
| request.event | P1: có event; P2: không có event (None/không có thuộc tính) -> nhánh nav_global | - | không có biên số – chỉ phân hoạch |
| phản hồi signal nav_event | P1: receiver trả list (gộp vào nav_event) | P2: receiver trả None/[]/dict/không phải list hoặc ném exception -> bỏ qua | số phần tử list: 0, 1, 2 |
| request.path so với nav_settings[*]['url'] | P1: trùng url 1 mục -> expanded True; P2: không trùng -> False | - | không có biên số – chỉ phân hoạch |
| event.custom_domain | P1: có giá trị (vd 'https://conf.example.org'); P2: rỗng/None | - | không có biên số – chỉ phân hoạch |
| quyền + event.is_public | P1: event không public và user có event.view_event; P2: user có schedule.orga_view_schedule; P3: không thỏa cả hai (vd public và chỉ có view_event) | - | không có biên số – chỉ phân hoạch |
| request.session['child_session_<pk>'] | P1: chưa có; P2: có và store.exists()=True; P3: có nhưng store.exists()=False (hết hạn) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U035-BB-01 | request.path: P1; request.user: P1; request.event: P1; phản hồi signal nav_event: P1; request.path so với nav_settings[*]['url']: P1; event.custom_domain: P1; quyền + event.is_public: P1; request.session['child_session_<pk>']: P1 | user orga đã đăng nhập; request.event=demo (is_public=False, custom_domain='https://conf.example.org'); user có event.view_event; receiver nav_event r1 trả [a,b]; nav_event_settings trả [{'url':'/orga/event/demo/settings/mail/'}]; session chưa có khóa child_session_<pk> | orga_events(request) với request.path='/orga/event/demo/settings/mail/' | context['nav_event']==[a,b]; context['nav_settings_expanded'] is True; có khóa 'html_head'; tạo SessionStore mới chứa 'pretalx_event_access_<pk>'=request.session.session_key; context['new_session']==store.session_key; request.session['child_session_<pk>']==store.session_key; context['pagination_sizes']==[50,100,250] | Đúng như kết quả mong đợi | Pass |
| U035-BB-02 | request.path so với nav_settings[*]['url']: P2; quyền + event.is_public: P2; request.session['child_session_<pk>']: P2 | user đăng nhập; event demo public, custom_domain set; user có schedule.orga_view_schedule; nav_event_settings trả [{'url':'/orga/event/demo/settings/mail/'}]; session['child_session_<pk>']='abc' và store.exists('abc')=True | orga_events(request) với request.path='/orga/event/demo/' | context['nav_settings_expanded'] is False; context['new_session']=='abc'; không tạo store mới; context['pagination_sizes']==[50,100,250] | Đúng như kết quả mong đợi | Pass |
| U035-BB-03 | request.session['child_session_<pk>']: P3 | path='/orga/event/demo/'; event public, custom_domain set; user có schedule.orga_view_schedule; session['child_session_<pk>']='abc' nhưng store.exists('abc')=False | orga_events(request) | Tạo store mới; context['new_session']==khóa mới != 'abc'; session['child_session_<pk>'] cập nhật thành khóa mới | Đúng như kết quả mong đợi | Pass |
| U035-BB-04 | quyền + event.is_public: P3 | path='/orga/event/demo/'; custom_domain set; event.is_public=True; user chỉ có event.view_event (không có orga_view_schedule) | orga_events(request) | Không có khóa 'new_session'; không tạo session store mới; vẫn có 'nav_event', 'pagination_sizes' | Đúng như kết quả mong đợi | Pass |
| U035-BB-05 | event.custom_domain: P2 | path='/orga/event/demo/'; event.custom_domain=''; user có mọi quyền | orga_events(request) | Không có khóa 'new_session'; session không bị ghi khóa child_session_<pk>; có 'html_head' và 'pagination_sizes' | Đúng như kết quả mong đợi | Pass |
| U035-BB-06 | request.event: P2 | user đăng nhập; request không có thuộc tính event; 3 receiver nav_global trả [{'label':'A'}], None, [] | orga_events(request) với request.path='/orga/event/' | context có 'settings' và 'nav_global' chỉ chứa các entry truthy ([{'label':'A'}]); không có khóa 'nav_event', 'pagination_sizes' | Đúng như kết quả mong đợi | Pass |
| U035-BB-07 | request.path: P2 | user đã đăng nhập | orga_events(request) với request.path='/' | Trả về {} (dict rỗng, không có khóa 'settings') | Đúng như kết quả mong đợi | Pass |
| U035-BB-08 | request.user: P2 | request không có thuộc tính user | orga_events(request) với request.path='/orga/' | Trả về {'settings': settings}, không ném AttributeError | Đúng như kết quả mong đợi | Pass |
| U035-BB-09 | request.user: P3 | request.user=AnonymousUser | orga_events(request) với request.path='/orga/' | Trả về {'settings': django.conf.settings}; không có nav_global/nav_event | Đúng như kết quả mong đợi | Pass |
| U035-BB-10 | phản hồi signal nav_event: P2 | path='/orga/event/demo/'; user orga; event demo; receiver r1 trả None, r2 trả {'x':1}, r3 ném ValueError | orga_events(request) | context['nav_event']==[]; exception của r3 không lan ra ngoài (send_robust); vẫn trả context đầy đủ | Đúng như kết quả mong đợi | Pass |
