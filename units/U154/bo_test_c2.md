# U154 · `ActionsColumn._render_button` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 330–354)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U154_ActionsColumn__render_button.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U154-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 8 → 5 → 6 → 5 → 7 → 8 → 9 → 8 → 10 → 11 → 10 → 12 → EXIT` | L332→L333 (Đúng); L332→L335 (Sai); L338→L339 (Đúng); L338→L347 (Sai); L340→L341 (Đúng); L340→L343 (Sai); L348→L349 (Đúng); L348→L351 (Sai); L352→L353 (Đúng); L352→L354 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U154-WB-01 | P1 | Kịch bản dựng trong test: actions column render button variants | assert '<button type="button" class="btn btn-sm btn-primary"' in btn_full; assert 'title="Edit &lt;item&gt;"' in btn_full; assert '<i class="fa fa-pencil"></i>Edit &amp; Save</button>' in btn_full; … (+5 assert) | L332→L333 (Đúng); L332→L335 (Sai); L338→L339 (Đúng); L338→L347 (Sai); L340→L341 (Đúng); L340→L343 (Sai); L348→L349 (Đúng); L348→L351 (Sai); L352→L353 (Đúng); L352→L354 (Sai) | Pass |
