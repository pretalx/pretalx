# U344 · `CRUDView.permission_object` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 520–523)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U344_CRUDView_permission_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U344-WB-01 | `START → 1 → 3 → EXIT` | L521→L523 (Sai) |
| P2 | U344-WB-02 | `START → 1 → 2 → EXIT` | L521→L522 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U344-WB-01 | P1 | is_generic=False | expected='instance-perm-obj' ¦ assert view.permission_object == expected | L521→L523 (Sai) | Pass |
| U344-WB-02 | P2 | is_generic=True | expected='generic-perm-obj' ¦ assert view.permission_object == expected | L521→L522 (Đúng) | Pass |
