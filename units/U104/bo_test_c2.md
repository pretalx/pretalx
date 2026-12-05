# U104 · `Command.handle` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/init.py` (dòng 56–128)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U104_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 20`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U104-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 7 → 5 → 4 → 10 → 11 → 10 → 12 → 13 → EXIT` | L63→L68 (Sai); L74→L75 (lặp); L74→L85 (thoát vòng lặp); L75→L74 (Sai); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L114 (Đúng) |
| P2 | U104-WB-02 | `START → 1 → 2 → 10 → 11 → 10 → 12 → 14 → EXIT` | L63→L64 (Đúng); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L115 (Sai) |
| P3 | U104-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L63→L68 (Sai); L74→L75 (lặp); L75→L76 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U104-WB-01 | P1 | Kịch bản dựng trong test: non interactive validation error exits | assert exc.value.code == -1; assert "[ERROR] Bad slug" in cmd.stdout.getvalue(); ném SystemExit | L63→L68 (Sai); L74→L75 (lặp); L74→L85 (thoát vòng lặp); L75→L74 (Sai); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L114 (Đúng) | Pass |
| U104-WB-02 | P2 | Kịch bản dựng trong test: interactive retries validation error and succeeds | assert calls == [("createsuperuser", True)]; assert "abort this command at any time" in output; assert "[ERROR] Invalid slug" in output; … (+2 assert) | L63→L64 (Đúng); L111→L112 (lặp); L111→L113 (thoát vòng lặp); L113→L115 (Sai) | Pass |
| U104-WB-03 | P3 | Kịch bản dựng trong test: non interactive missing env var exits | assert exc.value.code == -1; assert "DJANGO_SUPERUSER_EMAIL" in cmd.stdout.getvalue(); ném SystemExit | L63→L68 (Sai); L74→L75 (lặp); L75→L76 (Đúng) | Pass |
