# V2-138 · `BaseCfPStep.get_prev_applicable` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 65–70)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_138_BaseCfPStep_get_prev_applicable.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-138-WB-01 | `START → 1 → 2 → 4 → EXIT` | L67→L68 (Đúng); L68→L70 (Sai) |
| P2 | V2-138-WB-02 | `START → 1 → EXIT` | L67→thoát hàm (Sai) |
| P3 | V2-138-WB-03 | `START → 1 → 2 → 3 → EXIT` | L67→L68 (Đúng); L68→L69 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-138-WB-01 | P1 | `test_V2_138_C2_branch_L67_true_L68_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_138_BaseCfPStep_get_prev_applicable.py` | L67→L68 (Đúng); L68→L70 (Sai) | Pass |
| V2-138-WB-02 | P2 | `test_V2_138_C2_branch_L67_false_no_previous` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_138_BaseCfPStep_get_prev_applicable.py` | L67→thoát hàm (Sai) | Pass |
| V2-138-WB-03 | P3 | `test_V2_138_C2_branch_L67_true_L68_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_138_BaseCfPStep_get_prev_applicable.py` | L67→L68 (Đúng); L68→L69 (Đúng) | Pass |
