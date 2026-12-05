# V2-331 · `AccessCodeView.get_form_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 776–783)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_331_AccessCodeView_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-331-WB-01 | `START → 1 → 3 → EXIT` | L778→L783 (Sai) |
| P2 | V2-331-WB-02 | `START → 1 → 2 → EXIT` | L778→L781 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-331-WB-01 | P1 | `test_v2_331_c2_branch_false_no_track_in_get` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_331_AccessCodeView_get_form_kwargs.py` | L778→L783 (Sai) | Pass |
| V2-331-WB-02 | P2 | `test_v2_331_c2_branch_true_track_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_331_AccessCodeView_get_form_kwargs.py` | L778→L781 (Đúng) | Pass |
