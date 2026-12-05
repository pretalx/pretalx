# U273 · `_score_prefix` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/receivers.py` (dòng 29–33)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U273_score_prefix.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U273-WB-01 | `START → 1 → 2 → 1 → 2 → 3 → EXIT` | L30→L31 (lặp); L31→L30 (Sai); L31→L32 (Đúng) |
| P2 | U273-WB-02 | `START → 1 → 2 → 1 → 4 → 2 → 1 → EXIT` | L30→L31 (lặp); L30→L33 (thoát vòng lặp); L31→L30 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U273-WB-01 | P1 | name='independent_score_7' | expected='independent_score_' ¦ assert _score_prefix(name) == expected | L30→L31 (lặp); L31→L30 (Sai); L31→L32 (Đúng) | Pass |
| U273-WB-02 | P2 | name='other' | expected=None ¦ assert _score_prefix(name) == expected | L30→L31 (lặp); L30→L33 (thoát vòng lặp); L31→L30 (Sai) | Pass |
