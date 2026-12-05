# U242 · `_validate_safe_extra_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/context.py` (dòng 124–139)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U242_validate_safe_extra_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 9`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U242-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → EXIT → 4 → 3 → EXIT` | L125→L126 (Đúng); L125→L127 (Sai); L127→L128 (lặp); L127→thoát hàm (thoát vòng lặp); L128→L127 (Sai) |
| P2 | U242-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L125→L127 (Sai); L127→L128 (lặp); L128→L131 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U242-WB-01 | P1 | Kịch bản dựng trong test: accepts empty and allowed types | assert _validate_safe_extra_context(None) is None; assert _validate_safe_extra_context({}) is None | L125→L126 (Đúng); L125→L127 (Sai); L127→L128 (lặp); L127→thoát hàm (thoát vòng lặp); L128→L127 (Sai) | Pass |
| U242-WB-02 | P2 | bad_value=['list'] | ném TypeError | L125→L127 (Sai); L127→L128 (lặp); L128→L131 (Đúng) | Pass |
