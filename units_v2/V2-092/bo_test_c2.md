# V2-092 · `merged_speaker_availabilities` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/availability.py` (dòng 24–53)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_092_merged_speaker_availabilities.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 16`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-092-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 11 → 6 → 7 → 6 → 8 → 9 → 8 → 10 → EXIT` | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-092-WB-01 | P1 | `test_merged_speaker_availabilities_handles_zero_one_and_multiple_speakers` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_092_merged_speaker_availabilities.py` | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) | Pass |
