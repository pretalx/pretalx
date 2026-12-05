# V2-078 · `markdown_engine` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/rich_text.py` (dòng 278–339)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_078_markdown_engine.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = [{'from': 'B10', 'to': 'B11', 'label': ''}, {'from': 'B11', 'to': 'B14', 'label': ''}, {'from': 'B12', 'to': 'B13', 'label': 'Đúng'}, {'from': 'B12', 'to': 'B14', 'label': 'Sai'}, {'from': 'B13', 'to': 'B14', 'label': ''}, {'from': 'B14', 'to': 'B7', 'label': ''}, {'from': 'B15', 'to': 'EXIT', 'label': ''}, {'from': 'B16', 'to': 'EXIT', 'label': ''}, {'from': 'B17', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B15', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B8', 'label': 'lặp'}, {'from': 'B8', 'to': 'B12', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B11', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-078-WB-01 | `START → 1 → 2 → 1 → 9 → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → 6 → 7 → 6 → 8 → EXIT` | L306→L307 (lặp); L306→L316 (thoát vòng lặp); L307→L310 (Đúng); L307→L313 (Sai); L310→L311 (Đúng); L310→L312 (Sai); L313→L314 (Đúng); L313→L315 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-078-WB-01 | P1 | `test_V2_078_C2_all_loop_and_condition_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_078_markdown_engine.py` | L306→L307 (lặp); L306→L316 (thoát vòng lặp); L307→L310 (Đúng); L307→L313 (Sai); L310→L311 (Đúng); L310→L312 (Sai); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
