# V2-093 · `guess_schedule_version` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/release.py` (dòng 26–40)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_093_guess_schedule_version.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-093-WB-01 | `START → 1 → 2 → EXIT` | L27→L28 (Đúng) |
| P2 | V2-093-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 5 → 6 → 7 → 8 → EXIT` | L27→L30 (Sai); L33→L34 (lặp); L34→L33 (Sai); L34→L35 (Đúng); L37→L38 (Đúng) |
| P3 | V2-093-WB-03 | `START → 1 → 3 → 4 → 5 → 4 → 7 → 9 → EXIT` | L27→L30 (Sai); L33→L34 (lặp); L33→L37 (thoát vòng lặp); L34→L33 (Sai); L37→L40 (Sai) |
| P4 | V2-093-WB-04 | `START → 1 → 3 → 4 → 5 → 4 → 5 → 6 → 7 → 9 → EXIT` | L27→L30 (Sai); L33→L34 (lặp); L34→L33 (Sai); L34→L35 (Đúng); L37→L40 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-093-WB-01 | P1 | `test_c2_L27_true_no_current_schedule` | event = SimpleNamespace(current_schedule=None) | assert guess_schedule_version(event) == '0.1' | L27→L28 (Đúng) | Pass |
| V2-093-WB-02 | P2 | `test_c2_L27_false_L33_loop_L34_false_then_true_L37_true` | event = SimpleNamespace(current_schedule=SimpleNamespace(version='2.3')) | assert guess_schedule_version(event) == '2.4' | L27→L30 (Sai); L33→L34 (lặp); L34→L33 (Sai); L34→L35 (Đúng); L37→L38 (Đúng) | Pass |
| V2-093-WB-03 | P3 | `test_c2_L33_exit_without_break_L37_false` | event = SimpleNamespace(current_schedule=SimpleNamespace(version='alpha')) | assert guess_schedule_version(event) == '' | L27→L30 (Sai); L33→L34 (lặp); L33→L37 (thoát vòng lặp); L34→L33 (Sai); L37→L40 (Sai) | Pass |
| V2-093-WB-04 | P4 | `test_c2_L34_true_L37_false_non_digit_suffix` | event = SimpleNamespace(current_schedule=SimpleNamespace(version='v1-beta')) | assert guess_schedule_version(event) == '' | L27→L30 (Sai); L33→L34 (lặp); L34→L33 (Sai); L34→L35 (Đúng); L37→L40 (Sai) | Pass |
