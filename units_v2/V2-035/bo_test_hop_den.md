# Bộ kiểm thử Hộp đen hợp nhất — V2-035 (`orga_events`)

- **File nguồn:** `src/pretalx/orga/context_processors.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_035_orga_events.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `request.path` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: tiền tố chuỗi: '/orga' (thiếu 1 ký tự), '/orga/' (đúng mốc), '/orga/event/' (nom).
  - `phản hồi signal nav_event` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử list: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user`, `request.event`, `request.path so với nav_settings[*]['url']`, `event.custom_domain`, `quyền + event.is_public`, `request.session['child_session_<pk>']`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.path` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: bắt đầu bằng '/orga/' | P2: không bắt đầu bằng '/orga/' (vd '/', '/orga', '/ORGA/x') | tiền tố chuỗi: '/orga' (thiếu 1 ký tự), '/orga/' (đúng mốc), '/orga/event/' (nom) |
| `request.user` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: user đã đăng nhập (is_authenticated=True) | P2: request không có thuộc tính user / user=None; P3: AnonymousUser | Không có biên số – chỉ phân hoạch |
| `request.event` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có event; P2: không có event (None/không có thuộc tính) -> nhánh nav_global | - | Không có biên số – chỉ phân hoạch |
| `phản hồi signal nav_event` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: receiver trả list (gộp vào nav_event) | P2: receiver trả None/[]/dict/không phải list hoặc ném exception -> bỏ qua | số phần tử list: 0, 1, 2 |
| `request.path so với nav_settings[*]['url']` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: trùng url 1 mục -> expanded True; P2: không trùng -> False | - | Không có biên số – chỉ phân hoạch |
| `event.custom_domain` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có giá trị (vd 'https://conf.example.org'); P2: rỗng/None | - | Không có biên số – chỉ phân hoạch |
| `quyền + event.is_public` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: event không public và user có event.view_event; P2: user có schedule.orga_view_schedule; P3: không thỏa cả hai (vd public và chỉ có view_event) | - | Không có biên số – chỉ phân hoạch |
| `request.session['child_session_<pk>']` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: chưa có; P2: có và store.exists()=True; P3: có nhưng store.exists()=False (hết hạn) | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U035-BB-01` | Phân hoạch | request.path: P1; request.user: P1; request.event: P1; phản hồi signal nav_event: P1; request.path so với nav_settings[*]['url']: P1; event.custom_domain: P1; quyền + event.is_public: P1; request.session['child_session_<pk>']: P1 | user orga đã đăng nhập; request.event=demo (is_public=False, custom_domain='https://conf.example.org'); user có event.view_event; receiver nav_event r1 trả [a,b]; nav_event_settings trả [{'url':'/orga/event/demo/settings/mail/'}]; session chưa có khóa child_session_<pk> | orga_events(request) với request.path='/orga/event/demo/settings/mail/' | context['nav_event']==[a,b]; context['nav_settings_expanded'] is True; có khóa 'html_head'; tạo SessionStore mới chứa 'pretalx_event_access_<pk>'=request.session.session_key; context['new_session']==store.session_key; request.session['child_session_<pk>']==store.session_key; context['pagination_sizes']==[50,100,250] | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-02` | Phân hoạch | request.path so với nav_settings[*]['url']: P2; quyền + event.is_public: P2; request.session['child_session_<pk>']: P2 | user đăng nhập; event demo public, custom_domain set; user có schedule.orga_view_schedule; nav_event_settings trả [{'url':'/orga/event/demo/settings/mail/'}]; session['child_session_<pk>']='abc' và store.exists('abc')=True | orga_events(request) với request.path='/orga/event/demo/' | context['nav_settings_expanded'] is False; context['new_session']=='abc'; không tạo store mới; context['pagination_sizes']==[50,100,250] | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-03` | Phân hoạch | request.session['child_session_<pk>']: P3 | path='/orga/event/demo/'; event public, custom_domain set; user có schedule.orga_view_schedule; session['child_session_<pk>']='abc' nhưng store.exists('abc')=False | orga_events(request) | Tạo store mới; context['new_session']==khóa mới != 'abc'; session['child_session_<pk>'] cập nhật thành khóa mới | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-04` | Phân hoạch | quyền + event.is_public: P3 | path='/orga/event/demo/'; custom_domain set; event.is_public=True; user chỉ có event.view_event (không có orga_view_schedule) | orga_events(request) | Không có khóa 'new_session'; không tạo session store mới; vẫn có 'nav_event', 'pagination_sizes' | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-05` | Phân hoạch | event.custom_domain: P2 | path='/orga/event/demo/'; event.custom_domain=''; user có mọi quyền | orga_events(request) | Không có khóa 'new_session'; session không bị ghi khóa child_session_<pk>; có 'html_head' và 'pagination_sizes' | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-06` | Phân hoạch | request.event: P2 | user đăng nhập; request không có thuộc tính event; 3 receiver nav_global trả [{'label':'A'}], None, [] | orga_events(request) với request.path='/orga/event/' | context có 'settings' và 'nav_global' chỉ chứa các entry truthy ([{'label':'A'}]); không có khóa 'nav_event', 'pagination_sizes' | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-07` | Phân hoạch | request.path: P2 | user đã đăng nhập | orga_events(request) với request.path='/' | Trả về {} (dict rỗng, không có khóa 'settings') | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-08` | Phân hoạch | request.user: P2 | request không có thuộc tính user | orga_events(request) với request.path='/orga/' | Trả về {'settings': settings}, không ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-09` | Phân hoạch | request.user: P3 | request.user=AnonymousUser | orga_events(request) với request.path='/orga/' | Trả về {'settings': django.conf.settings}; không có nav_global/nav_event | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-10` | Phân hoạch | phản hồi signal nav_event: P2 | path='/orga/event/demo/'; user orga; event demo; receiver r1 trả None, r2 trả {'x':1}, r3 ném ValueError | orga_events(request) | context['nav_event']==[]; exception của r3 không lan ra ngoài (send_robust); vẫn trả context đầy đủ | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-11` | Biên | request.path: '/orga/' (đúng mốc) | user đã đăng nhập; request không có event; không receiver nav_global | orga_events(request) với request.path='/orga/' | Coi là trang orga: trả về {'settings': settings, 'nav_global': []} | Đúng như kết quả mong đợi | **Pass** |
| `U035-BB-12` | Cận biên | request.path: '/orga' (thiếu '/') | user đã đăng nhập, có event | orga_events(request) với request.path='/orga' | Trả về {} – không coi là trang orga | Đúng như kết quả mong đợi | **Pass** |
