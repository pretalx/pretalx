# U174 · `merged_speaker_availabilities` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/availability.py` (dòng 24–53)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U174_merged_speaker_availabilities.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 16`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U174-WB-01 | `START → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 11 → 6 → 7 → 6 → 8 → 9 → 8 → 10 → EXIT` | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U174-WB-01 | P1 | Kịch bản dựng trong test: handles zero one and multiple speakers | assert result == { 10: [], 11: ["union", a1], 12: ["intersection", [a1], [a2, a3]], } | L32→L33 (lặp); L32→L35 (thoát vòng lặp); L41→L42 (lặp); L41→L53 (thoát vòng lặp); L47→L48 (Đúng); L47→L49 (Sai); L49→L50 (Đúng); L49→L52 (Sai) | Pass |
