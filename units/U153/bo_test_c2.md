# U153 · `TemplateColumn.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 174–216)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U153_TemplateColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U153-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 7 → 4 → 5 → 4 → 6 → 7 → 8 → 10 → 12 → EXIT` | L181→L182 (Đúng); L183→L184 (lặp); L183→L188 (thoát vòng lặp); L184→L185 (Đúng); L184→L187 (Sai); L203→L204 (Đúng); L214→L216 (Sai) |
| P2 | U153-WB-02 | `START → 1 → 3 → 7 → 9 → 10 → 11 → EXIT` | L181→L183 (Sai); L183→L188 (thoát vòng lặp); L203→L209 (Sai); L214→L215 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U153-WB-01 | P1 | Kịch bản dựng trong test: template column render inline template with dict context and callable | assert rendered == "hi-Alice:T-Alice-V-3" | L181→L182 (Đúng); L183→L184 (lặp); L183→L188 (thoát vòng lặp); L184→L185 (Đúng); L184→L187 (Sai); L203→L204 (Đúng); L214→L216 (Sai) | Pass |
| U153-WB-02 | P2 | Kịch bản dựng trong test: template column render cached template and empty placeholder | assert rendered == "EMPTY"; assert ctx.autoescape is False | L181→L183 (Sai); L183→L188 (thoát vòng lặp); L203→L209 (Sai); L214→L215 (Đúng) | Pass |
