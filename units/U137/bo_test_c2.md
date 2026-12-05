# U137 · `PretalxTable.has_event_permission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 163–171)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U137_PretalxTable_has_event_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U137-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 7 → 4 → 5 → 4 → 6 → EXIT` | L164→L165 (Đúng); L164→L166 (Sai); L166→L167 (Đúng); L166→L171 (Sai); L168→L169 (Đúng); L168→L170 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U137-WB-01 | P1 | Kịch bản dựng trong test: pretalx table has event permission branches | assert table.has_event_permission("") is False; assert table.has_event_permission("ev.view") is False; assert table.has_event_permission("ev.view") is True; … (+3 assert) | L164→L165 (Đúng); L164→L166 (Sai); L166→L167 (Đúng); L166→L171 (Sai); L168→L169 (Đúng); L168→L170 (Sai) | Pass |
