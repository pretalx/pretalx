# V2-158 · `QuestionColumn.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 514–525)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_158_QuestionColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-158-WB-01 | `START → 1 → 3 → 5 → EXIT` | L517→L522 (Sai); L522→L524 (Sai) |
| P2 | V2-158-WB-02 | `START → 1 → 2 → EXIT` | L517→L518 (Đúng) |
| P3 | V2-158-WB-03 | `START → 1 → 3 → 4 → EXIT` | L517→L522 (Sai); L522→L523 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-158-WB-01 | P1 | `test_c2_l522_false_existing_context` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_158_QuestionColumn_render.py` | L517→L522 (Sai); L522→L524 (Sai) | Pass |
| V2-158-WB-02 | P2 | `test_c2_l517_true_no_answer` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_158_QuestionColumn_render.py` | L517→L518 (Đúng) | Pass |
| V2-158-WB-03 | P3 | `test_c2_l522_true_context_is_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_158_QuestionColumn_render.py` | L517→L522 (Sai); L522→L523 (Đúng) | Pass |
