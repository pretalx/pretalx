# U075 · `log_initial` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/text/console.py` (dòng 91–136)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U075_log_initial.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| os.geteuid() | P1: !=0; P2: 0 → in cảnh báo root | P3: không tồn tại (Windows) → bỏ qua | không có biên số – chỉ phân hoạch |
| settings.CONFIG_FILES | P1: danh sách khác rỗng | P2: không có/rỗng → dừng | không có biên số – chỉ phân hoạch |
| settings.PLUGINS | P1: rỗng; P2: ngắn (<=92 ký tự); P3: dài (>92) → xuống dòng thụt 11 khoảng trắng | - | độ dài chuỗi plugin: 92, 93 |
| settings.DEBUG | P1: False; P2: True → dòng 'DEVELOPMENT MODE...' | - | không có biên số – chỉ phân hoạch |
| số dòng thông tin so với chiều cao hình (7) | P1: >=7; P2: 6 | - | 6, 7, 8 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U075-BB-01 | os.geteuid(): P1; settings.CONFIG_FILES: P1; settings.PLUGINS: P1; settings.DEBUG: P2; số dòng thông tin so với chiều cao hình (7): P1 | mock os.geteuid→1000; CONFIG_FILES=['/etc/pretalx.cfg']; DATABASES={'default': {}}; PLUGINS=[]; DEBUG=True | log_initial() | start_box/end_box gọi 1 lần; 7 print_line box=True; dòng 'Database:  None ()' (không lỗi); dòng cuối 'DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!' bold=True | Đúng như kết quả mong đợi | Pass |
| U075-BB-02 | os.geteuid(): P2; settings.CONFIG_FILES: P1; settings.PLUGINS: P2; settings.DEBUG: P2; số dòng thông tin so với chiều cao hình (7): P1 | mock os.geteuid→0; CONFIG_FILES=['/etc/pretalx.cfg'], DATABASES default ENGINE='django.db.backends.postgresql', NAME='pretalx'; mock print_line/start_box/end_box; PLUGINS=['pretalx_pages']; DEBUG=True | log_initial() | print_line('You are running pretalx as root, why?', bold=True) được gọi; vẫn vẽ hộp 8 dòng gồm 'Plugins:   pretalx_pages' và dòng DEVELOPMENT MODE | Đúng như kết quả mong đợi | Pass |
| U075-BB-03 | os.geteuid(): P1; settings.CONFIG_FILES: P1; settings.PLUGINS: P3; settings.DEBUG: P1; số dòng thông tin so với chiều cao hình (7): P1 | mock os.geteuid→1000; CONFIG_FILES=['/etc/pretalx.cfg'], DATABASES default ENGINE='django.db.backends.postgresql', NAME='pretalx'; mock print_line/start_box/end_box; PLUGINS gồm nhiều plugin sao cho ', '.join() dài 150 ký tự; DEBUG=False | log_initial() | 2 dòng plugin; dòng thứ hai bắt đầu bằng 11 khoảng trắng (sau phần hình); tổng 8 dòng | Đúng như kết quả mong đợi | Pass |
| U075-BB-04 | os.geteuid(): P3 | os.geteuid không tồn tại (AttributeError, như Windows); CONFIG_FILES=['/etc/pretalx.cfg'], DATABASES default ENGINE='django.db.backends.postgresql', NAME='pretalx'; mock print_line/start_box/end_box | log_initial() | Không ném lỗi; không in cảnh báo root; vẫn vẽ hộp | Đúng như kết quả mong đợi | Pass |
| U075-BB-05 | settings.CONFIG_FILES: P2 | mock os.geteuid→1000; CONFIG_FILES=[] | log_initial() | Return sớm; không gọi start_box/print_line | Đúng như kết quả mong đợi | Pass |
