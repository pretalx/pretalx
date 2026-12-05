# U030 · `TableExportForm._get_columns` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 139–161)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U030_TableExportForm__get_columns.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U030-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → EXIT` | L140→L142 (Sai); L142→L144 (Sai); L144→L148 (Sai); L148→L151 (Sai); L152→L153 (Đúng) |
| P2 | U030-WB-02 | `START → 1 → 2 → 10 → 12 → EXIT` | L140→L141 (Đúng); L152→L154 (Sai) |
| P3 | U030-WB-03 | `START → 1 → 3 → 4 → 10 → 12 → EXIT` | L140→L142 (Sai); L142→L143 (Đúng); L152→L154 (Sai) |
| P4 | U030-WB-04 | `START → 1 → 3 → 5 → 6 → 10 → 12 → EXIT` | L140→L142 (Sai); L142→L144 (Sai); L144→L145 (Đúng); L152→L154 (Sai) |
| P5 | U030-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 12 → EXIT` | L140→L142 (Sai); L142→L144 (Sai); L144→L148 (Sai); L148→L149 (Đúng); L152→L154 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U030-WB-01 | P1 | mode='fallback' | expected=['title'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L144 (Sai); L144→L148 (Sai); L148→L151 (Sai); L152→L153 (Đúng) | Pass |
| U030-WB-02 | P2 | mode='bound' | expected=['state', 'title'] ¦ assert form._get_columns() == expected | L140→L141 (Đúng); L152→L154 (Sai) | Pass |
| U030-WB-03 | P3 | mode='instance' | expected=['state'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L143 (Đúng); L152→L154 (Sai) | Pass |
| U030-WB-04 | P4 | mode='live_table' | expected=['title'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L144 (Sai); L144→L145 (Đúng); L152→L154 (Sai) | Pass |
| U030-WB-05 | P5 | mode='preferences' | expected=['state', 'title'] ¦ assert form._get_columns() == expected | L140→L142 (Sai); L142→L144 (Sai); L144→L148 (Sai); L148→L149 (Đúng); L152→L154 (Sai) | Pass |
