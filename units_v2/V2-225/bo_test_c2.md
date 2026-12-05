# V2-225 · `DedraftMixin.get_form_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 354–358)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_225_DedraftMixin_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-225-WB-01 | `START → 1 → 3 → EXIT` | L356→L358 (Sai) |
| P2 | V2-225-WB-02 | `START → 1 → 2 → EXIT` | L356→L357 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-225-WB-01 | P1 | `test_v2_225_c2_branch_l356_false_skips_dedraft_key` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_225_DedraftMixin_get_form_kwargs.py` | L356→L358 (Sai) | Pass |
| V2-225-WB-02 | P2 | `test_v2_225_c2_branch_l356_true_sets_dedraft_key` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_225_DedraftMixin_get_form_kwargs.py` | L356→L357 (Đúng) | Pass |
