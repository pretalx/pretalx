# U087 · `check_system_email` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/checks.py` (dòng 119–158)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U087_check_system_email.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U087-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 11 → EXIT` | L120→L122 (Sai); L125→L126 (Đúng); L130→L131 (Đúng); L140→L141 (Đúng); L149→L158 (Sai) |
| P2 | U087-WB-02 | `START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L120→L122 (Sai); L125→L128 (Sai); L130→L140 (Sai); L140→L149 (Sai); L149→L150 (Đúng) |
| P3 | U087-WB-03 | `START → 1 → 2 → EXIT` | L120→L121 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U087-WB-01 | P1 | Kịch bản dựng trong test: missing fields and both tls ssl | assert [m.id for m in messages] == ["pretalx.W003", "pretalx.E002"]; assert messages[0].level == WARNING; assert "mail.host, mail.port, mail.from" in messages[0].msg; … (+1 assert) | L120→L122 (Sai); L125→L126 (Đúng); L130→L131 (Đúng); L140→L141 (Đúng); L149→L158 (Sai) | Pass |
| U087-WB-02 | P2 | Kịch bản dựng trong test: missing options and invalid from | assert [m.id for m in messages] == ["pretalx.E003"]; assert messages[0].level == ERROR | L120→L122 (Sai); L125→L128 (Sai); L130→L140 (Sai); L140→L149 (Sai); L149→L150 (Đúng) | Pass |
| U087-WB-03 | P3 | Kịch bản dựng trong test: skips when app configs given | assert checks.check_system_email(app_configs=["pretalx.common"]) == [] | L120→L121 (Đúng) | Pass |
