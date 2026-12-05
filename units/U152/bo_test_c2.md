# U152 · `FunctionOrderMixin.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 62–85)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U152_FunctionOrderMixin___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 22`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U152-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 6 → 7 → 8 → 7 → 14 → 8 → 9 → 8 → 10 → 11 → 12 → 11 → 13 → EXIT` | L64→L67 (Sai); L67→L68 (Đúng); L68→L69 (Đúng); L68→L70 (Sai); L71→L72 (lặp); L71→L83 (thoát vòng lặp); L72→L73 (Đúng); L72→L76 (Sai); L77→L78 (Đúng); L77→L80 (Sai) |
| P2 | U152-WB-02 | `START → 1 → 2 → EXIT` | L64→L65 (Đúng) |
| P3 | U152-WB-03 | `START → 1 → 3 → 15 → EXIT` | L64→L67 (Sai); L67→L85 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U152-WB-01 | P1 | Kịch bản dựng trong test: function order mixin init with single string and expressions | assert col_single.order_function_lookup == {}; assert col_single.super_order_by == ["title"]; assert col_mixed.order_function_lookup == { "speaker": expr, "code": plain_expr, }; … (+1 assert) | L64→L67 (Sai); L67→L68 (Đúng); L68→L69 (Đúng); L68→L70 (Sai); L71→L72 (lặp); L71→L83 (thoát vòng lặp); L72→L73 (Đúng); L72→L76 (Sai); L77→L78 (Đúng); L77→L80 (Sai) | Pass |
| U152-WB-02 | P2 | Kịch bản dựng trong test: function order mixin init with dict | assert col.order_function_lookup == {"name": expr}; assert col.super_order_by == ["name"] | L64→L65 (Đúng) | Pass |
| U152-WB-03 | P3 | Kịch bản dựng trong test: function order mixin init with none | assert col.order_function_lookup == {}; assert col.super_order_by is None | L64→L67 (Sai); L67→L85 (Sai) | Pass |
