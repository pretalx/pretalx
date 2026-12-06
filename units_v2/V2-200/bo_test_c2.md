# V2-200 · `can_view_reviewer_names` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/rules.py` (dòng 122–129)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_200_can_view_reviewer_names.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-200-WB-01 | `START → 1 → 3 → 4 → EXIT` | L125→L127 (Sai); L127→L128 (Đúng) |
| P2 | V2-200-WB-02 | `START → 1 → 2 → EXIT` | L125→L126 (Đúng) |
| P3 | V2-200-WB-03 | `START → 1 → 3 → 5 → EXIT` | L125→L127 (Sai); L127→L129 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-200-WB-01 | P1 | `test_can_view_reviewer_names_branches[phase1-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_200_can_view_reviewer_names.py` | L125→L127 (Sai); L127→L128 (Đúng) | Pass |
| V2-200-WB-02 | P2 | `test_can_view_reviewer_names_branches[None-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_200_can_view_reviewer_names.py` | L125→L126 (Đúng) | Pass |
| V2-200-WB-03 | P3 | `test_can_view_reviewer_names_branches[phase2-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_200_can_view_reviewer_names.py` | L125→L127 (Sai); L127→L129 (Sai) | Pass |
