# V2-383 · `cancel_signup` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/signup.py` (dòng 101–110)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_383_cancel_signup.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-383-WB-01 | `START → 1 → 3 → EXIT` | L105→L107 (Sai) |
| P2 | V2-383-WB-02 | `START → 1 → 2 → EXIT` | L105→L106 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-383-WB-01 | P1 | `test_V2_383_C2_L105_false_cancels_signup` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_383_cancel_signup.py` | L105→L107 (Sai) | Pass |
| V2-383-WB-02 | P2 | `test_V2_383_C2_L105_true_not_signup` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_383_cancel_signup.py` | L105→L106 (Đúng) | Pass |
