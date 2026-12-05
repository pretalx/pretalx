# U305 · `submission_state_facets` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 196–215)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U305_submission_state_facets.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U305-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L204→L205 (Đúng); L204→L206 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U305-WB-01 | P1 | Kịch bản dựng trong test: with and without usable states | assert res_all == {"submitted": 5}; assert res_usable == {"submitted": 3, "pending_state__accepted": 2} | L204→L205 (Đúng); L204→L206 (Sai) | Pass |
