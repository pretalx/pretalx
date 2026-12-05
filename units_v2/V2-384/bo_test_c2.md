# V2-384 · `ReviewScoreCategoryForm.get_label_fields` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 181–184)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'lặp'}, {'from': 'B1', 'to': 'EXIT', 'label': 'thoát vòng lặp'}, {'from': 'B2', 'to': 'B1', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-384-WB-01 | `START → 1 → 2 → 1 → EXIT` | L182→L183 (lặp); L182→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-384-WB-01 | P1 | `test_V2_384_C2_L182_loop_multiple_times` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_384_ReviewScoreCategoryForm_get_label_fields.py` | L182→L183 (lặp); L182→thoát hàm (thoát vòng lặp) | Pass |
