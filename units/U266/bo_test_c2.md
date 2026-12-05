# U266 · `check_admin_email` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/checks.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U266_check_admin_email.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U266-WB-01 | `START → 1 → 3 → 5 → EXIT` | L104→L106 (Sai); L106→L115 (Sai) |
| P2 | U266-WB-02 | `START → 1 → 2 → EXIT` | L104→L105 (Đúng) |
| P3 | U266-WB-03 | `START → 1 → 3 → 4 → EXIT` | L104→L106 (Sai); L106→L107 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U266-WB-01 | P1 | Kịch bản dựng trong test: ok when admins configured | assert checks.check_admin_email(app_configs=None) == [] | L104→L106 (Sai); L106→L115 (Sai) | Pass |
| U266-WB-02 | P2 | Kịch bản dựng trong test: skips when app configs given | assert checks.check_admin_email(app_configs=["pretalx.common"]) == [] | L104→L105 (Đúng) | Pass |
| U266-WB-03 | P3 | Kịch bản dựng trong test: warns when admins empty | assert len(messages) == 1; assert messages[0].level == INFO; assert messages[0].id == "pretalx.I002" | L104→L106 (Sai); L106→L107 (Đúng) | Pass |
