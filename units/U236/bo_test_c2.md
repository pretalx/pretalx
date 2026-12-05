# U236 · `times` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/times.py` (dòng 11–20)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U236_times.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U236-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L13→L15 (Sai); L16→L18 (Sai); L18→L20 (Sai) |
| P2 | U236-WB-02 | `START → 1 → 3 → 4 → EXIT` | L13→L15 (Sai); L16→L17 (Đúng) |
| P3 | U236-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L13→L15 (Sai); L16→L18 (Sai); L18→L19 (Đúng) |
| P4 | U236-WB-04 | `START → 1 → 2 → EXIT` | L13→L14 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U236-WB-01 | P1 | value='0' | expected='0 times' ¦ assert str(times(value)) == expected | L13→L15 (Sai); L16→L18 (Sai); L18→L20 (Sai) | Pass |
| U236-WB-02 | P2 | value=1 | expected='once' ¦ assert str(times(value)) == expected | L13→L15 (Sai); L16→L17 (Đúng) | Pass |
| U236-WB-03 | P3 | value=2 | expected='twice' ¦ assert str(times(value)) == expected | L13→L15 (Sai); L16→L18 (Sai); L18→L19 (Đúng) | Pass |
| U236-WB-04 | P4 | value=None | expected='' ¦ assert str(times(value)) == expected | L13→L14 (Đúng) | Pass |
