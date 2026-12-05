# U400 · `can_view_reviewer_names` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/rules.py` (dòng 122–129)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U400_can_view_reviewer_names.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U400-WB-01 | `START → 1 → 3 → 4 → EXIT` | L125→L127 (Sai); L127→L128 (Đúng) |
| P2 | U400-WB-02 | `START → 1 → 2 → EXIT` | L125→L126 (Đúng) |
| P3 | U400-WB-03 | `START → 1 → 3 → 5 → EXIT` | L125→L127 (Sai); L127→L129 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U400-WB-01 | P1 | phase=namespace(can_see_reviewer_names=True) | expected=True ¦ assert can_view_reviewer_names(None, obj) is expected | L125→L127 (Sai); L127→L128 (Đúng) | Pass |
| U400-WB-02 | P2 | phase=None | expected=False ¦ assert can_view_reviewer_names(None, obj) is expected | L125→L126 (Đúng) | Pass |
| U400-WB-03 | P3 | phase=namespace(can_see_reviewer_names=False) | expected=False ¦ assert can_view_reviewer_names(None, obj) is expected | L125→L127 (Sai); L127→L129 (Sai) | Pass |
