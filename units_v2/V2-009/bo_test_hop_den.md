# Bộ kiểm thử Hộp đen hợp nhất — V2-009 (`Command.handle`)

- **File nguồn:** `src/pretalx/common/management/commands/shell.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_009_Command_handle.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `is_non_interactive(options)`, `print_sql`, `unsafe_disable_scopes`, `Input [self] → event (slug)`, `no_startup / PYTHONSTARTUP`, `Input [self] → interface / IPython`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `is_non_interactive(options)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False (TTY); P2: True (có --command / stdin pipe) → verbosity=0 | - | không có biên số – chỉ phân hoạch |
| `print_sql` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False; P2: True → bật debug cursor | - | không có biên số – chỉ phân hoạch |
| `unsafe_disable_scopes` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False; P2: True → chạy không scope | - | không có biên số – chỉ phân hoạch |
| `Input [self] → event (slug)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: slug tồn tại (không phân biệt hoa thường, có khoảng trắng bao quanh) | P2: None/'' → lỗi; P3: không tồn tại → 'Event not found!' | không có biên số – chỉ phân hoạch |
| `no_startup / PYTHONSTARTUP` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: không có → tạo file startup tạm; P2: có → chạy thẳng trong scope | - | không có biên số – chỉ phân hoạch |
| `Input [self] → interface / IPython` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'python'/'bpython' → kiểu '>>>'; P2: khác + có IPython → 'In [0]'; P3: khác + không có IPython → '>>>' | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U046-BB-01` | Phân hoạch | is_non_interactive(options): P1; print_sql: P1; unsafe_disable_scopes: P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P1 | môi trường TTY, không --command; Event slug 'demo'; PYTHONSTARTUP chưa đặt; mock BaseShell.handle | call_command('shell', event='  DEMO ', interface='python') | Tìm được event 'demo' (self.scoped_event); trong lúc super().handle chạy: PYTHONSTARTUP trỏ file .py chứa "event = Event.objects.get(slug='demo')"; stdout '>>> event' và repr(event); sau khi xong PYTHONSTARTUP bị xoá và file tạm bị xoá | Đúng như kết quả mong đợi | **Pass** |
| `U046-BB-02` | Phân hoạch | is_non_interactive(options): P2; print_sql: P2; unsafe_disable_scopes: P2 | logger 'django.db.backends' không có handler; mock BaseShell.handle | call_command('shell', print_sql=True, unsafe_disable_scopes=True, command='1') | options['verbosity']==0; connection.force_debug_cursor=True; logger level DEBUG + 1 StreamHandler; super().handle gọi trong scopes_disabled(), không cần event | Đúng như kết quả mong đợi | **Pass** |
| `U046-BB-03` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P2 | môi trường TTY; Event 'demo'; mock BaseShell.handle | call_command('shell', event='demo', no_startup=True) | super().handle gọi trong scope(event); không ghi PYTHONSTARTUP, không tạo file tạm | Đúng như kết quả mong đợi | **Pass** |
| `U046-BB-04` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P2 | TTY; IPython cài sẵn; Event 'demo' | call_command('shell', event='demo') | stdout chứa 'In [0]: event' và 'Out[0]: <repr event>' | Đúng như kết quả mong đợi | **Pass** |
| `U046-BB-05` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P3 | TTY; mock import IPython ném ImportError; Event 'demo' | call_command('shell', event='demo') | stdout chứa '>>> event' | Đúng như kết quả mong đợi | **Pass** |
| `U046-BB-06` | Phân hoạch | event (slug): P2 (None) | TTY; không truyền event, unsafe_disable_scopes=False | call_command('shell') | stdout 'Call this command with an --event or disable scoping with --unsafe-disable-scopes!'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `U046-BB-07` | Phân hoạch | event (slug): P2 ('') | TTY | call_command('shell', event='') | Như trên: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `U046-BB-08` | Phân hoạch | event (slug): P3 | không có event 'nope' | call_command('shell', event='nope') | stdout 'Event not found!'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
