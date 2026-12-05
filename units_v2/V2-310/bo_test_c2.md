# U360 · `add_html_below_session_pages` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/receivers.py` (dòng 37–45)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U360_add_html_below_session_pages.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U360-WB-01 | `START → 2 → 4 → EXIT` | L43→L45 (Sai) |
| P2 | U360-WB-02 | `START → 2 → 3 → EXIT` | L43→L44 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U360-WB-01 | P1 | display_settings={} | expected='' ¦ assert result == expected | L43→L45 (Sai) | Pass |
| U360-WB-02 | P2 | display_settings={'texts': {'agenda_session_below': '**Note**'}} | expected='rendered:**Note**' ¦ assert result == expected | L43→L44 (Đúng) | Pass |
