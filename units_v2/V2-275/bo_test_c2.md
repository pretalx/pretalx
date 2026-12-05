# V2-275 · `CRUDView.get_reverse_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 489–492)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_275_CRUDView_get_reverse_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-275-WB-01 | `START → 1 → 2 → EXIT` | L490→L491 (Đúng) |
| P2 | V2-275-WB-02 | `START → 1 → 3 → EXIT` | L490→L492 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-275-WB-01 | P1 | `test_c2_branch_L490_L491_with_instance` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_275_CRUDView_get_reverse_kwargs.py` | L490→L491 (Đúng) | Pass |
| V2-275-WB-02 | P2 | `test_c2_branch_L490_L492_without_instance` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_275_CRUDView_get_reverse_kwargs.py` | L490→L492 (Sai) | Pass |
