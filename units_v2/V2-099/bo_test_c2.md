# V2-099 · `has_reviewer_access` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/rules.py` (dòng 156–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_099_has_reviewer_access.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B6', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B10', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-099-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 10 → EXIT` | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L174 (Sai) |
| P2 | V2-099-WB-02 | `START → 1 → 2 → EXIT` | L157→L158 (Đúng) |
| P3 | V2-099-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L157→L159 (Sai); L164→L169 (Đúng) |
| P4 | V2-099-WB-04 | `START → 1 → 3 → 4 → 6 → 11 → EXIT` | L157→L159 (Sai); L164→L170 (Sai); L170→L175 (Sai) |
| P5 | V2-099-WB-05 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → EXIT` | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L173 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-099-WB-01 | P1 | `test_c2_L170_true_L172_false_track_filter` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_099_has_reviewer_access.py` | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L174 (Sai) | Pass |
| V2-099-WB-02 | P2 | `test_c2_L157_true_none_and_anonymous` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_099_has_reviewer_access.py` | L157→L158 (Đúng) | Pass |
| V2-099-WB-03 | P3 | `test_c2_L162_except_attribute_error_and_object_does_not_exist` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_099_has_reviewer_access.py` | L157→L159 (Sai); L164→L169 (Đúng) | Pass |
| V2-099-WB-04 | P4 | `test_c2_L170_false_assigned_reviewers` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_099_has_reviewer_access.py` | L157→L159 (Sai); L164→L170 (Sai); L170→L175 (Sai) | Pass |
| V2-099-WB-05 | P5 | `test_c2_L170_true_L172_true_all_tracks_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_099_has_reviewer_access.py` | L157→L159 (Sai); L164→L170 (Sai); L170→L171 (Đúng); L172→L173 (Đúng) | Pass |
