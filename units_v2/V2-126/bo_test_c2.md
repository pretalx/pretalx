# V2-126 · `QuestionOrgaForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 440–461)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_126_QuestionOrgaForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B6', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'B9', 'label': ''}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-126-WB-01 | `START → 1 → 2 → 3 → 4 → 6 → 7 → EXIT` | L448→L449 (Đúng); L450→L451 (Đúng); L454→L458 (Đúng) |
| P2 | V2-126-WB-02 | `START → 1 → 3 → 5 → 6 → 8 → EXIT` | L448→L450 (Sai); L450→L453 (Sai); L454→L460 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-126-WB-01 | P1 | `test_c2_reviewer_pops_all_three` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_126_QuestionOrgaForm___init.py` | L448→L449 (Đúng); L450→L451 (Đúng); L454→L458 (Đúng) | Pass |
| V2-126-WB-02 | P2 | `test_c2_submission_with_tracks_and_subtypes` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_126_QuestionOrgaForm___init.py` | L448→L450 (Sai); L450→L453 (Sai); L454→L460 (Sai) | Pass |
