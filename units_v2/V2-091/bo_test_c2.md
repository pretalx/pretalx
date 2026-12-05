# V2-091 · `User.get_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 207–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_091_User_get_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B6', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B10', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-091-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L214→L217 (Sai); L217→L218 (Đúng); L219→L220 (Đúng) |
| P2 | V2-091-WB-02 | `START → 1 → 3 → 7 → 8 → 10 → EXIT` | L214→L217 (Sai); L217→L223 (Sai); L228→L230 (Sai) |
| P3 | V2-091-WB-03 | `START → 1 → 2 → EXIT` | L214→L215 (Đúng) |
| P4 | V2-091-WB-04 | `START → 1 → 3 → 7 → 8 → 9 → EXIT` | L214→L217 (Sai); L217→L223 (Sai); L228→L229 (Đúng) |
| P5 | V2-091-WB-05 | `START → 1 → 3 → 4 → 5 → 7 → EXIT` | L214→L217 (Sai); L217→L218 (Đúng); L219→L223 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-091-WB-01 | P1 | `test_c2_L214_false_L217_true_L219_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_091_User_get_speaker.py` | L214→L217 (Sai); L217→L218 (Đúng); L219→L220 (Đúng) | Pass |
| V2-091-WB-02 | P2 | `test_c2_L217_false_L228_false_create_new` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_091_User_get_speaker.py` | L214→L217 (Sai); L217→L223 (Sai); L228→L230 (Sai) | Pass |
| V2-091-WB-03 | P3 | `test_c2_L214_true_cache_hit` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_091_User_get_speaker.py` | L214→L215 (Đúng) | Pass |
| V2-091-WB-04 | P4 | `test_c2_L217_false_L228_true_not_create` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_091_User_get_speaker.py` | L214→L217 (Sai); L217→L223 (Sai); L228→L229 (Đúng) | Pass |
| V2-091-WB-05 | P5 | `test_c2_L217_true_L219_false_db_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_091_User_get_speaker.py` | L214→L217 (Sai); L217→L218 (Đúng); L219→L223 (Sai) | Pass |
