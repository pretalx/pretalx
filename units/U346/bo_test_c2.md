# U346 · `OrgaTableMixin._clamp_page_size` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 688–693)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U346_OrgaTableMixin__clamp_page_size.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U346-WB-01 | `START → 1 → 3 → EXIT` | L689→L693 (Sai) |
| P2 | U346-WB-02 | `START → 1 → 2 → EXIT` | L689→L692 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U346-WB-01 | P1 | max_page_size=0; size=120 | expected=120 ¦ assert view._clamp_page_size(size) == expected | L689→L693 (Sai) | Pass |
| U346-WB-02 | P2 | max_page_size=50; size=120 | expected=50 ¦ assert view._clamp_page_size(size) == expected | L689→L692 (Đúng) | Pass |
