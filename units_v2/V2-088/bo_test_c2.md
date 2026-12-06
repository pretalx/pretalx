# V2-088 · `ReviewSubmission.get_success_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 708–733)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_088_ReviewSubmission_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-088-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 8 → 10 → 12 → EXIT` | L710→L714 (Sai); L720→L725 (Đúng); L726→L728 (Sai); L730→L732 (Sai) |
| P2 | V2-088-WB-02 | `START → 1 → 3 → 4 → 9 → 10 → 11 → EXIT` | L710→L714 (Sai); L720→L729 (Sai); L730→L731 (Đúng) |
| P3 | V2-088-WB-03 | `START → 1 → 2 → EXIT` | L710→L711 (Đúng) |
| P4 | V2-088-WB-04 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 10 → 11 → EXIT` | L710→L714 (Sai); L720→L725 (Đúng); L726→L727 (Đúng); L730→L731 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-088-WB-01 | P1 | `test_c2_branch_L720_true_L726_false_L730_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_088_ReviewSubmission_get_success_url.py` | L710→L714 (Sai); L720→L725 (Đúng); L726→L728 (Sai); L730→L732 (Sai) | Pass |
| V2-088-WB-02 | P2 | `test_c2_branch_L710_false_L720_false_L730_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_088_ReviewSubmission_get_success_url.py` | L710→L714 (Sai); L720→L729 (Sai); L730→L731 (Đúng) | Pass |
| V2-088-WB-03 | P3 | `test_c2_branch_L710_true_save_returns_immediately` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_088_ReviewSubmission_get_success_url.py` | L710→L711 (Đúng) | Pass |
| V2-088-WB-04 | P4 | `test_c2_branch_L720_true_L726_true_L730_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_088_ReviewSubmission_get_success_url.py` | L710→L714 (Sai); L720→L725 (Đúng); L726→L727 (Đúng); L730→L731 (Đúng) | Pass |
