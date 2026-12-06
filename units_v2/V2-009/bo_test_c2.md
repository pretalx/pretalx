# V2-009 · `Command.handle` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/shell.py` (dòng 59–141)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_009_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 36`, `V(G) = 13`, `C2 = 18/18 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-009-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 6 → 7 → EXIT` | L60→L61 (Đúng); L63→L64 (Đúng); L69→L70 (Đúng); L69→L73 (Sai); L73→L74 (Đúng) |
| P2 | V2-009-WB-02 | `START → 1 → 3 → 6 → 8 → 9 → 10 → 12 → 13 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L79 (Đúng) |
| P3 | V2-009-WB-03 | `START → 1 → 3 → 6 → 8 → 10 → 11 → 12 → 13 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L88 (Đúng) |
| P4 | V2-009-WB-04 | `START → 1 → 3 → 6 → 8 → 10 → 12 → 13 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L99 (Đúng) |
| P5 | V2-009-WB-05 | `START → 1 → 3 → 6 → 8 → 10 → 12 → 14 → 15 → 16 → 17 → 19 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L117 (Đúng); L122→L123 (Đúng) |
| P6 | V2-009-WB-06 | `START → 1 → 3 → 6 → 8 → 10 → 12 → 14 → 16 → 18 → 19 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L122 (Sai); L122→L126 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-009-WB-01 | P1 | `test_handle_unsafe_disable_scopes_and_print_sql` | cmd = _make_command(monkeypatch, non_interactive=True); logger = logging.getLogger('django.db.backends'); orig_handlers = list(logger.handlers) (+3 thiết lập) | Khớp kiểm tra trong `test_handle_unsafe_disable_scopes_and_print_sql` | L60→L61 (Đúng); L63→L64 (Đúng); L69→L70 (Đúng); L69→L73 (Sai); L73→L74 (Đúng) | Pass |
| V2-009-WB-02 | P2 | `test_handle_missing_event_flag_exits` | cmd = _make_command(monkeypatch); cmd.handle(no_startup=False) | Ném ngoại lệ (pytest.raises(SystemExit)); assert exc.value.code == -1; assert 'Call this command with an --event' in cmd._buffer.getvalue() | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L79 (Đúng) | Pass |
| V2-009-WB-03 | P3 | `test_handle_unknown_event_exits` | cmd = _make_command(monkeypatch); cmd.handle(event=' missing ', no_startup=False) | Ném ngoại lệ (pytest.raises(SystemExit)); assert exc.value.code == -1; assert 'Event not found!' in cmd._buffer.getvalue() | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L88 (Đúng) | Pass |
| V2-009-WB-04 | P4 | `test_handle_skips_startup_when_no_startup_is_true` | cmd = _make_command(monkeypatch); event = SimpleNamespace(slug='conf25'); scoped = [] (+1 thiết lập) | assert result == 'no-startup-ok'; assert cmd.scoped_event is event; assert scoped == [{'event': event}] | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L99 (Đúng) | Pass |
| V2-009-WB-05 | P5 | `test_handle_interactive_ipython_style_and_cleanup` | cmd = _make_command(monkeypatch); event = SimpleNamespace(slug='conf25'); seen_startup = [] (+1 thiết lập) | assert result == 'ipython-ok'; assert 'In [0]: event' in cmd._buffer.getvalue(); assert 'PYTHONSTARTUP' not in shell_mod.os.environ (+2 assert) | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L117 (Đúng); L122→L123 (Đúng) | Pass |
| V2-009-WB-06 | P6 | `test_handle_interactive_python_interface_and_missing_startup_file` | cmd = _make_command(monkeypatch); event = SimpleNamespace(slug='conf25'); result = cmd.handle(event='conf25', no_startup=False, interface='python') | assert result == 'python-ok'; assert '>>> event' in cmd._buffer.getvalue() | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L122 (Sai); L122→L126 (Sai) | Pass |
