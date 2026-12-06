# V2-016 · `ProfileView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 141–199)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_016_ProfileView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 24`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-016-WB-01 | `START → 1 → 3 → 9 → 13 → 14 → 15 → 18 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L198 (Sai) |
| P2 | V2-016-WB-02 | `START → 1 → 3 → 4 → 5 → 7 → 18 → EXIT` | L142→L146 (Sai); L146→L147 (Đúng); L154→L160 (Sai); L160→L198 (Sai) |
| P3 | V2-016-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → EXIT` | L142→L146 (Sai); L146→L147 (Đúng); L154→L155 (Đúng); L160→L161 (Đúng) |
| P4 | V2-016-WB-04 | `START → 1 → 3 → 9 → 10 → 11 → 18 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L198 (Sai) |
| P5 | V2-016-WB-05 | `START → 1 → 2 → EXIT` | L142→L143 (Đúng) |
| P6 | V2-016-WB-06 | `START → 1 → 3 → 9 → 13 → 17 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L196 (Sai) |
| P7 | V2-016-WB-07 | `START → 1 → 3 → 9 → 10 → 11 → 12 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L176 (Đúng) |
| P8 | V2-016-WB-08 | `START → 1 → 3 → 9 → 13 → 14 → 15 → 16 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L188 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-016-WB-01 | P1 | `test_profile_view_post_questions_form[False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L198 (Sai) | Pass |
| V2-016-WB-02 | P2 | `test_profile_view_post_login_form[False-changed_data1]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L146 (Sai); L146→L147 (Đúng); L154→L160 (Sai); L160→L198 (Sai) | Pass |
| V2-016-WB-03 | P3 | `test_profile_view_post_login_form[True-changed_data0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L146 (Sai); L146→L147 (Đúng); L154→L155 (Đúng); L160→L161 (Đúng) | Pass |
| V2-016-WB-04 | P4 | `test_profile_view_post_profile_form[False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L198 (Sai) | Pass |
| V2-016-WB-05 | P5 | `test_profile_view_post_cancel_email_change` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L143 (Đúng) | Pass |
| V2-016-WB-06 | P6 | `test_profile_view_post_falls_back_to_super_get` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L196 (Sai) | Pass |
| V2-016-WB-07 | P7 | `test_profile_view_post_profile_form[True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L176 (Đúng) | Pass |
| V2-016-WB-08 | P8 | `test_profile_view_post_questions_form[True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_016_ProfileView_post.py` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L188 (Đúng) | Pass |
