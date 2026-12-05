# V2-379 · `annotate_assigned_reviews` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 324–328)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_379_annotate_assigned_reviews.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-379-WB-01 | `START → 1 → 3 → EXIT` | L325→L327 (Sai) |
| P2 | V2-379-WB-02 | `START → 1 → 2 → EXIT` | L325→L326 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-379-WB-01 | P1 | `test_V2_379_C2_L325_false_annotates_exists_subquery` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_379_annotate_assigned_reviews.py` | L325→L327 (Sai) | Pass |
| V2-379-WB-02 | P2 | `test_V2_379_C2_L325_true_already_annotated` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_379_annotate_assigned_reviews.py` | L325→L326 (Đúng) | Pass |
