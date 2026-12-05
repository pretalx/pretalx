# U335 · `render_export` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 414–421)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U335_render_export.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U335-WB-01 | `START → 1 → 3 → EXIT` | L416→L418 (Sai) |
| P2 | U335-WB-02 | `START → 1 → 2 → EXIT` | L416→L417 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U335-WB-01 | P1 | Kịch bản dựng trong test: success | assert calls == [ ("init", event, {"delimiter": ";"}), ("build", tz), ("export", fake_table, out, tz), ] | L416→L418 (Sai) | Pass |
| U335-WB-02 | P2 | Kịch bản dựng trong test: unknown format raises | ném export.ExportError | L416→L417 (Đúng) | Pass |
