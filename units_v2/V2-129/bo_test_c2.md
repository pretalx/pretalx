# V2-129 · `TalkView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/talk.py` (dòng 110–125)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_129_TalkView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-129-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L116→L118 (Sai); L123→L125 (Sai) |
| P2 | V2-129-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L116→L118 (Sai); L123→L124 (Đúng) |
| P3 | V2-129-WB-03 | `START → 1 → 2 → EXIT` | L116→L117 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-129-WB-01 | P1 | `test_V2_129_C2_branch_L116_false_L123_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_129_TalkView_get_context_data.py` | L116→L118 (Sai); L123→L125 (Sai) | Pass |
| V2-129-WB-02 | P2 | `test_V2_129_C2_branch_L116_false_L123_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_129_TalkView_get_context_data.py` | L116→L118 (Sai); L123→L124 (Đúng) | Pass |
| V2-129-WB-03 | P3 | `test_V2_129_C2_branch_L116_true_no_perm` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_129_TalkView_get_context_data.py` | L116→L117 (Đúng) | Pass |
