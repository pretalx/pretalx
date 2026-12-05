# U293 · `ReviewAssignment.form_type` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 823–827)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U293_ReviewAssignment_form_type.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U293-WB-01 | `START → 1 → 2 → EXIT` | L825→L826 (Đúng) |
| P2 | U293-WB-02 | `START → 1 → 3 → EXIT` | L825→L827 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U293-WB-01 | P1 | direction=None | expected='reviewer' ¦ assert view.form_type == expected | L825→L826 (Đúng) | Pass |
| U293-WB-02 | P2 | direction='reviewer' | expected='reviewer' ¦ assert view.form_type == expected | L825→L827 (Sai) | Pass |
