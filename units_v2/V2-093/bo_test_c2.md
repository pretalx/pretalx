# V2-093 · `guess_schedule_version` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/release.py` (dòng 26–40)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_093_guess_schedule_version.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'lặp'}, {'from': 'B4', 'to': 'B7', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B4', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-093-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 5 → 6 → 7 → 8 → EXIT` | L27→L30 (Sai); L33→L34 (lặp); L34→L33 (Sai); L34→L35 (Đúng); L37→L38 (Đúng) |
| P2 | V2-093-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 7 → 5 → 4 → 7 → 9 → EXIT` | L27→L30 (Sai); L33→L34 (lặp); L33→L37 (thoát vòng lặp); L34→L33 (Sai); L37→L40 (Sai) |
| P3 | V2-093-WB-03 | `START → 1 → 2 → EXIT` | L27→L28 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-093-WB-01 | P1 | `test_c2_L27_false_L33_loop_L34_false_then_true_L37_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_093_guess_schedule_version.py` | L27→L30 (Sai); L33→L34 (lặp); L34→L33 (Sai); L34→L35 (Đúng); L37→L38 (Đúng) | Pass |
| V2-093-WB-02 | P2 | `test_c2_L33_exit_without_break_L37_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_093_guess_schedule_version.py` | L27→L30 (Sai); L33→L34 (lặp); L33→L37 (thoát vòng lặp); L34→L33 (Sai); L37→L40 (Sai) | Pass |
| V2-093-WB-03 | P3 | `test_c2_L27_true_no_current_schedule` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_093_guess_schedule_version.py` | L27→L28 (Đúng) | Pass |
