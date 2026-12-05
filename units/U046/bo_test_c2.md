# U046 · `Command.handle` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/shell.py` (dòng 59–141)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U046_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 25`, `E = 32`, `V(G) = 11`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U046-WB-01 | `START → 1 → 3 → 6 → 8 → 10 → 12 → 14 → 15 → 17 → 18 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L117 (Đúng); L122→L123 (Đúng) |
| P2 | U046-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 4 → 6 → 7 → EXIT` | L60→L61 (Đúng); L63→L64 (Đúng); L69→L70 (Đúng); L69→L73 (Sai); L73→L74 (Đúng) |
| P3 | U046-WB-03 | `START → 1 → 3 → 6 → 8 → 10 → 12 → 14 → 17 → 19 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L122 (Sai); L122→L126 (Sai) |
| P4 | U046-WB-04 | `START → 1 → 3 → 6 → 8 → 9 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L79 (Đúng) |
| P5 | U046-WB-05 | `START → 1 → 3 → 6 → 8 → 10 → 12 → 13 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L99 (Đúng) |
| P6 | U046-WB-06 | `START → 1 → 3 → 6 → 8 → 10 → 11 → EXIT` | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L88 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U046-WB-01 | P1 | Kịch bản dựng trong test: interactive ipython style and cleanup | assert result == "ipython-ok"; assert "In [0]: event" in cmd._buffer.getvalue(); assert "PYTHONSTARTUP" not in shell_mod.os.environ; … (+2 assert) | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L117 (Đúng); L122→L123 (Đúng) | Pass |
| U046-WB-02 | P2 | Kịch bản dựng trong test: unsafe disable scopes and print sql | assert result == "super-ok"; assert super_calls == [{"verbosity": 0}]; assert shell_mod.connection.force_debug_cursor is True; … (+2 assert) | L60→L61 (Đúng); L63→L64 (Đúng); L69→L70 (Đúng); L69→L73 (Sai); L73→L74 (Đúng) | Pass |
| U046-WB-03 | P3 | Kịch bản dựng trong test: interactive python interface and missing startup file | assert result == "python-ok"; assert ">>> event" in cmd._buffer.getvalue() | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L104 (Sai); L116→L122 (Sai); L122→L126 (Sai) | Pass |
| U046-WB-04 | P4 | Kịch bản dựng trong test: missing event flag exits | assert exc.value.code == -1; assert "Call this command with an --event" in cmd._buffer.getvalue(); ném SystemExit | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L79 (Đúng) | Pass |
| U046-WB-05 | P5 | Kịch bản dựng trong test: skips startup when no startup is true | assert result == "no-startup-ok"; assert cmd.scoped_event is event; assert scoped == [{"event": event}] | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L90 (Sai); L92→L99 (Đúng) | Pass |
| U046-WB-06 | P6 | Kịch bản dựng trong test: unknown event exits | assert exc.value.code == -1; assert "Event not found!" in cmd._buffer.getvalue(); ném SystemExit | L60→L63 (Sai); L63→L73 (Sai); L73→L77 (Sai); L78→L86 (Sai); L87→L88 (Đúng) | Pass |
