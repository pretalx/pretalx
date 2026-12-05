# V2-259 · `JSONSerializer.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 184–202)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_259_JSONSerializer_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B4', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-259-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L191→L192 (lặp); L191→L202 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-259-WB-01 | P1 | `test_V2_259_c2_loop_one_and_multiple_rows_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_259_JSONSerializer_render.py` | L191→L192 (lặp); L191→L202 (thoát vòng lặp) | Pass |
