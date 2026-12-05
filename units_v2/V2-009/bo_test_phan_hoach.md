# U046 · `Command.handle` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/shell.py` (dòng 59–141)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U046_Command_handle.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `is_non_interactive(options)`, `print_sql`, `unsafe_disable_scopes`, `Input [self] → event (slug)`, `no_startup / PYTHONSTARTUP`, `Input [self] → interface / IPython`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| is_non_interactive(options) | P1: False (TTY); P2: True (có --command / stdin pipe) → verbosity=0 | - | không có biên số – chỉ phân hoạch |
| print_sql | P1: False; P2: True → bật debug cursor | - | không có biên số – chỉ phân hoạch |
| unsafe_disable_scopes | P1: False; P2: True → chạy không scope | - | không có biên số – chỉ phân hoạch |
| Input [self] → event (slug) | P1: slug tồn tại (không phân biệt hoa thường, có khoảng trắng bao quanh) | P2: None/'' → lỗi; P3: không tồn tại → 'Event not found!' | không có biên số – chỉ phân hoạch |
| no_startup / PYTHONSTARTUP | P1: không có → tạo file startup tạm; P2: có → chạy thẳng trong scope | - | không có biên số – chỉ phân hoạch |
| Input [self] → interface / IPython | P1: 'python'/'bpython' → kiểu '>>>'; P2: khác + có IPython → 'In [0]'; P3: khác + không có IPython → '>>>' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U046-BB-01 | is_non_interactive(options): P1; print_sql: P1; unsafe_disable_scopes: P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P1 | môi trường TTY, không --command; Event slug 'demo'; PYTHONSTARTUP chưa đặt; mock BaseShell.handle | call_command('shell', event='  DEMO ', interface='python') | Tìm được event 'demo' (self.scoped_event); trong lúc super().handle chạy: PYTHONSTARTUP trỏ file .py chứa "event = Event.objects.get(slug='demo')"; stdout '>>> event' và repr(event); sau khi xong PYTHONSTARTUP bị xoá và file tạm bị xoá | Đúng như kết quả mong đợi | Pass |
| U046-BB-02 | is_non_interactive(options): P2; print_sql: P2; unsafe_disable_scopes: P2 | logger 'django.db.backends' không có handler; mock BaseShell.handle | call_command('shell', print_sql=True, unsafe_disable_scopes=True, command='1') | options['verbosity']==0; connection.force_debug_cursor=True; logger level DEBUG + 1 StreamHandler; super().handle gọi trong scopes_disabled(), không cần event | Đúng như kết quả mong đợi | Pass |
| U046-BB-03 | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P2 | môi trường TTY; Event 'demo'; mock BaseShell.handle | call_command('shell', event='demo', no_startup=True) | super().handle gọi trong scope(event); không ghi PYTHONSTARTUP, không tạo file tạm | Đúng như kết quả mong đợi | Pass |
| U046-BB-04 | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P2 | TTY; IPython cài sẵn; Event 'demo' | call_command('shell', event='demo') | stdout chứa 'In [0]: event' và 'Out[0]: <repr event>' | Đúng như kết quả mong đợi | Pass |
| U046-BB-05 | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P3 | TTY; mock import IPython ném ImportError; Event 'demo' | call_command('shell', event='demo') | stdout chứa '>>> event' | Đúng như kết quả mong đợi | Pass |
| U046-BB-06 | event (slug): P2 (None) | TTY; không truyền event, unsafe_disable_scopes=False | call_command('shell') | stdout 'Call this command with an --event or disable scoping with --unsafe-disable-scopes!'; SystemExit(-1) | Đúng như kết quả mong đợi | Pass |
| U046-BB-07 | event (slug): P2 ('') | TTY | call_command('shell', event='') | Như trên: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | Pass |
| U046-BB-08 | event (slug): P3 | không có event 'nope' | call_command('shell', event='nope') | stdout 'Event not found!'; SystemExit(-1) | Đúng như kết quả mong đợi | Pass |
