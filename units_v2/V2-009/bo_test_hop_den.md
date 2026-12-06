# Kiểm thử Hộp đen hợp nhất — V2-009 (`Command.handle`)

- **File nguồn:** `src/pretalx/common/management/commands/shell.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_009_Command_handle.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Is_non_interactive(options) | P1: False (TTY); P2: True (có --command / stdin pipe) → verbosity=0 | — |
| Print_sql | P1: False; P2: True → bật debug cursor | — |
| Unsafe_disable_scopes | P1: False; P2: True → chạy không scope | — |
| Event (slug) | P1: slug tồn tại (không phân biệt hoa thường, có khoảng trắng bao quanh) | P2: None/'' → lỗi; P3: không tồn tại → 'Event not found!' |
| No_startup / PYTHONSTARTUP | P1: không có → tạo file startup tạm; P2: có → chạy thẳng trong scope | — |
| Interface / IPython | P1: 'python'/'bpython' → kiểu '>>>'; P2: khác + có IPython → 'In [0]'; P3: khác + không có IPython → '>>>' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-009-BB-01` | Phân hoạch | is_non_interactive(options): P1; print_sql: P1; unsafe_disable_scopes: P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P1 | môi trường TTY, không --command; Event slug 'demo'; PYTHONSTARTUP chưa đặt; mock BaseShell.handle | call_command('shell', event='  DEMO ', interface='python') | Tìm được event 'demo' (self.scoped_event); trong lúc super().handle chạy: PYTHONSTARTUP trỏ file .py chứa "event = Event.objects.get(slug='demo')"; stdout '>>> event' và repr(event); sau khi xong PYTHONSTARTUP bị xoá và file tạm bị xoá | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-02` | Phân hoạch | is_non_interactive(options): P2; print_sql: P2; unsafe_disable_scopes: P2 | logger 'django.db.backends' không có handler; mock BaseShell.handle | call_command('shell', print_sql=True, unsafe_disable_scopes=True, command='1') | options['verbosity']==0; connection.force_debug_cursor=True; logger level DEBUG + 1 StreamHandler; super().handle gọi trong scopes_disabled(), không cần event | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-03` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P2 | môi trường TTY; Event 'demo'; mock BaseShell.handle | call_command('shell', event='demo', no_startup=True) | super().handle gọi trong scope(event); không ghi PYTHONSTARTUP, không tạo file tạm | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-04` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P2 | TTY; IPython cài sẵn; Event 'demo' | call_command('shell', event='demo') | stdout chứa 'In [0]: event' và 'Out[0]: <repr event>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-05` | Phân hoạch | is_non_interactive(options): P1; event (slug): P1; no_startup / PYTHONSTARTUP: P1; interface / IPython: P3 | TTY; mock import IPython ném ImportError; Event 'demo' | call_command('shell', event='demo') | stdout chứa '>>> event' | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-06` | Phân hoạch | event (slug): P2 (None) | TTY; không truyền event, unsafe_disable_scopes=False | call_command('shell') | stdout 'Call this command with an --event or disable scoping with --unsafe-disable-scopes!'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-07` | Phân hoạch | event (slug): P2 ('') | TTY | call_command('shell', event='') | Như trên: thông báo lỗi + SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-009-BB-08` | Phân hoạch | event (slug): P3 | không có event 'nope' | call_command('shell', event='nope') | stdout 'Event not found!'; SystemExit(-1) | Đúng như kết quả mong đợi | **Pass** |
