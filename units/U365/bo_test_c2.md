# U365 · `SpeakerTable.value_has_arrived` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 285–288)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U365_SpeakerTable_value_has_arrived.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U365-WB-01 | `START → 1 → 2 → EXIT` | L286→L287 (Đúng) |
| P2 | U365-WB-02 | `START → 1 → 3 → EXIT` | L286→L288 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U365-WB-01 | P1 | accepted_submission_count=0; has_arrived=True | expected=None ¦ assert table.value_has_arrived(record) is expected | L286→L287 (Đúng) | Pass |
| U365-WB-02 | P2 | accepted_submission_count=1; has_arrived=False | expected=False ¦ assert table.value_has_arrived(record) is expected | L286→L288 (Sai) | Pass |
