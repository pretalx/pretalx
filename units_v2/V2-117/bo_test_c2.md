# V2-117 · `ReviewAssignmentForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 36–70)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_117_ReviewAssignmentForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-117-WB-01 | `START → 1 → 2 → 1 → 6 → 2 → 3 → 2 → 5 → 3 → 1 → 3 → 4 → EXIT` | L62→L65 (lặp); L62→L70 (thoát vòng lặp); L65→L66 (Đúng); L65→L69 (Sai); L66→L62 (thoát vòng lặp); L66→L67 (lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-117-WB-01 | P1 | `test_review_assignment_form_init_uses_event_defaults_and_groups_teams` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_117_ReviewAssignmentForm___init.py` | L62→L65 (lặp); L62→L70 (thoát vòng lặp); L65→L66 (Đúng); L65→L69 (Sai); L66→L62 (thoát vòng lặp); L66→L67 (lặp) | Pass |
