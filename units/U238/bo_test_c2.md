# U238 · `CRUDView.get_success_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 455–460)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U238_CRUDView_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U238-WB-01 | `START → 1 → 3 → 5 → EXIT` | L456→L458 (Sai); L458→L460 (Sai) |
| P2 | U238-WB-02 | `START → 1 → 2 → EXIT` | L456→L457 (Đúng) |
| P3 | U238-WB-03 | `START → 1 → 3 → 4 → EXIT` | L456→L458 (Sai); L458→L459 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U238-WB-01 | P1 | action='create'; detail_is_update=False | expected_call=('detail', 'OBJ') ¦ assert view.get_success_url() == expected_call | L456→L458 (Sai); L458→L460 (Sai) | Pass |
| U238-WB-02 | P2 | Kịch bản dựng trong test: crud view get success url prefers next url | assert view.get_success_url() == "/custom-next/" | L456→L457 (Đúng) | Pass |
| U238-WB-03 | P3 | action='delete'; detail_is_update=False | expected_call=('list', None) ¦ assert view.get_success_url() == expected_call | L456→L458 (Sai); L458→L459 (Đúng) | Pass |
