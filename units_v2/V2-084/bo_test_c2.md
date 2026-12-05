# V2-084 · `CfPEditorMixin.get_step_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 894–930)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_084_CfPEditorMixin_get_step_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'khớp'}, {'from': 'B3', 'to': 'B5', 'label': 'không khớp'}, {'from': 'B4', 'to': 'B10', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'khớp'}, {'from': 'B5', 'to': 'B9', 'label': 'không khớp'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B10', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B8', 'label': 'lặp'}, {'from': 'B8', 'to': 'B7', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-084-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 8 → 11 → EXIT` | L896→L899 (Sai); L908→L912 (không khớp); L912→L913 (khớp); L916→L920 (lặp); L916→L930 (thoát vòng lặp) |
| P2 | V2-084-WB-02 | `START → 1 → 3 → 4 → 6 → 10 → EXIT` | L896→L899 (Sai); L908→L912 (không khớp); L912→L926 (không khớp) |
| P3 | V2-084-WB-03 | `START → 1 → 2 → EXIT` | L896→L897 (Đúng) |
| P4 | V2-084-WB-04 | `START → 1 → 3 → 4 → 5 → EXIT` | L896→L899 (Sai); L908→L909 (khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-084-WB-01 | P1 | `test_V2_084_C2_branch_step_questions_loop` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_084_CfPEditorMixin_get_step_context.py` | L896→L899 (Sai); L908→L912 (không khớp); L912→L913 (khớp); L916→L920 (lặp); L916→L930 (thoát vòng lặp) | Pass |
| V2-084-WB-02 | P2 | `test_V2_084_C2_branch_default_case` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_084_CfPEditorMixin_get_step_context.py` | L896→L899 (Sai); L908→L912 (không khớp); L912→L926 (không khớp) | Pass |
| V2-084-WB-03 | P3 | `test_V2_084_C2_branch_step_not_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_084_CfPEditorMixin_get_step_context.py` | L896→L897 (Đúng) | Pass |
| V2-084-WB-04 | P4 | `test_V2_084_C2_branch_step_user` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_084_CfPEditorMixin_get_step_context.py` | L896→L899 (Sai); L908→L909 (khớp) | Pass |
