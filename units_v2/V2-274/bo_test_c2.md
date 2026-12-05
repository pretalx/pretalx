# V2-274 · `CRUDView.get_form_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 429–435)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_274_CRUDView_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-274-WB-01 | `START → 1 → 2 → EXIT` | L432→L433 (Đúng) |
| P2 | V2-274-WB-02 | `START → 1 → 3 → EXIT` | L432→L435 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-274-WB-01 | P1 | `test_c2_branch_L432_L433_adds_locales_and_event` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_274_CRUDView_get_form_kwargs.py` | L432→L433 (Đúng) | Pass |
| V2-274-WB-02 | P2 | `test_c2_branch_L432_L435_returns_empty_dict` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_274_CRUDView_get_form_kwargs.py` | L432→L435 (Sai) | Pass |
