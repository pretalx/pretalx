# V2-098 · `Submission.signup_status` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 731–741)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_098_Submission_signup_status.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-098-WB-01 | `START → 1 → 2 → EXIT` | L732→L733 (Đúng) |
| P2 | V2-098-WB-02 | `START → 1 → 3 → 4 → EXIT` | L732→L734 (Sai); L734→L735 (Đúng) |
| P3 | V2-098-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L732→L734 (Sai); L734→L736 (Sai); L736→L737 (Đúng) |
| P4 | V2-098-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L732→L734 (Sai); L734→L736 (Sai); L736→L738 (Sai); L739→L740 (Đúng) |
| P5 | V2-098-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L732→L734 (Sai); L734→L736 (Sai); L736→L738 (Sai); L739→L741 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-098-WB-01 | P1 | `test_c2_L732_true_annotated` | Gọi `test_c2_L732_true_annotated` | assert Submission.signup_status.func(_sub(annotated=SignupStatus.OPEN)) == SignupStatus.OPEN | L732→L733 (Đúng) | Pass |
| V2-098-WB-02 | P2 | `test_c2_L732_false_L734_true_flag_off` | Gọi `test_c2_L732_false_L734_true_flag_off` | assert Submission.signup_status.func(_sub(flag=False)) is None | L732→L734 (Sai); L734→L735 (Đúng) | Pass |
| V2-098-WB-03 | P3 | `test_c2_L734_false_L736_true_not_required` | Gọi `test_c2_L734_false_L736_true_not_required` | assert Submission.signup_status.func(_sub(flag=True, req=False)) is None | L732→L734 (Sai); L734→L736 (Sai); L736→L737 (Đúng) | Pass |
| V2-098-WB-04 | P4 | `test_c2_L736_false_L739_true_full` | Gọi `test_c2_L736_false_L739_true_full` | assert Submission.signup_status.func(_sub(flag=True, req=True, cap=5, count=5)) == SignupStatus.FULL | L732→L734 (Sai); L734→L736 (Sai); L736→L738 (Sai); L739→L740 (Đúng) | Pass |
| V2-098-WB-05 | P5 | `test_c2_L739_false_open_none_and_below` | Gọi `test_c2_L739_false_open_none_and_below` | assert Submission.signup_status.func(_sub(flag=True, req=True, cap=None, count=10)) == SignupStatus.OPEN; assert Submission.signup_status.func(_sub(flag=True, req=True, cap=5, count=4)) == SignupStatus.OPEN | L732→L734 (Sai); L734→L736 (Sai); L736→L738 (Sai); L739→L741 (Sai) | Pass |
