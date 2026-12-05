# U253 · `Availability.union` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/availability.py` (dòng 144–161)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U253_Availability_union.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U253-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 8 → 5 → 6 → 5 → 7 → EXIT` | L148→L151 (Sai); L155→L156 (lặp); L155→L161 (thoát vòng lặp); L156→L157 (Đúng); L156→L159 (Sai) |
| P2 | U253-WB-02 | `START → 1 → 2 → EXIT` | L148→L149 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U253-WB-01 | P1 | Kịch bản dựng trong test: merges overlapping and keeps disjoint | assert len(result) == 2; assert (result[0].start.hour, result[0].end.hour) == (9, 12); assert (result[1].start.hour, result[1].end.hour) == (14, 16) | L148→L151 (Sai); L155→L156 (lặp); L155→L161 (thoát vòng lặp); L156→L157 (Đúng); L156→L159 (Sai) | Pass |
| U253-WB-02 | P2 | Kịch bản dựng trong test: empty list | assert Availability.union([]) == [] | L148→L149 (Đúng) | Pass |
