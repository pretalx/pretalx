# V2-041 · `questions_for_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 53–90)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_041_questions_for_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 22`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-041-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L89 (Sai) |
| P2 | V2-041-WB-02 | `START → 1 → 2 → 12 → 14 → EXIT` | L65→L66 (Đúng); L86→L89 (Sai) |
| P3 | V2-041-WB-03 | `START → 1 → 3 → 4 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L72 (Đúng); L86→L89 (Sai) |
| P4 | V2-041-WB-04 | `START → 1 → 3 → 5 → 6 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L75 (Đúng); L86→L89 (Sai) |
| P5 | V2-041-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 12 → 14 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L79 (Đúng); L86→L89 (Sai) |
| P6 | V2-041-WB-06 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 12 → 13 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L87 (Đúng) |
| P7 | V2-041-WB-07 | `START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L84 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-041-WB-01 | P1 | `test_questions_for_user_branches[False-perms4-False-False-default]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_041_questions_for_user.py` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-02 | P2 | `test_questions_for_user_branches[False-perms0-True-True-all_objects]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_041_questions_for_user.py` | L65→L66 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-03 | P3 | `test_questions_for_user_branches[False-perms1-True-False-default]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_041_questions_for_user.py` | L65→L70 (Sai); L70→L72 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-04 | P4 | `test_questions_for_user_branches[False-perms2-False-False-all_objects]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_041_questions_for_user.py` | L65→L70 (Sai); L70→L73 (Sai); L73→L75 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-05 | P5 | `test_questions_for_user_branches[False-perms3-False-False-all_objects]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_041_questions_for_user.py` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L79 (Đúng); L86→L89 (Sai) | Pass |
| V2-041-WB-06 | P6 | `test_questions_for_user_branches[True-perms5-False-False-default]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_041_questions_for_user.py` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L87 (Đúng) | Pass |
| V2-041-WB-07 | P7 | `test_questions_for_user_returns_none_without_permissions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_041_questions_for_user.py` | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L84 (Sai) | Pass |
