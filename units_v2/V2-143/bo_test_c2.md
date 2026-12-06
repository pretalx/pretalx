# V2-143 · `check_admin_email` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/checks.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_143_check_admin_email.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-143-WB-01 | `START → 1 → 3 → 5 → EXIT` | L104→L106 (Sai); L106→L115 (Sai) |
| P2 | V2-143-WB-02 | `START → 1 → 2 → EXIT` | L104→L105 (Đúng) |
| P3 | V2-143-WB-03 | `START → 1 → 3 → 4 → EXIT` | L104→L106 (Sai); L106→L107 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-143-WB-01 | P1 | `test_check_admin_email_ok_when_admins_configured` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_143_check_admin_email.py` | L104→L106 (Sai); L106→L115 (Sai) | Pass |
| V2-143-WB-02 | P2 | `test_check_admin_email_skips_when_app_configs_given` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_143_check_admin_email.py` | L104→L105 (Đúng) | Pass |
| V2-143-WB-03 | P3 | `test_check_admin_email_warns_when_admins_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_143_check_admin_email.py` | L104→L106 (Sai); L106→L107 (Đúng) | Pass |
