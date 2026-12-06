# V2-142 · `SubmissionConfirmView.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_142_SubmissionConfirmView_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-142-WB-01 | `START → 1 → 3 → 5 → EXIT` | L337→L339 (Sai); L339→L343 (Sai) |
| P2 | V2-142-WB-02 | `START → 1 → 2 → EXIT` | L337→L338 (Đúng) |
| P3 | V2-142-WB-03 | `START → 1 → 3 → 4 → EXIT` | L337→L339 (Sai); L339→L342 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-142-WB-01 | P1 | `test_submission_confirm_view_dispatch_with_perm_calls_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_142_SubmissionConfirmView_dispatch.py` | L337→L339 (Sai); L339→L343 (Sai) | Pass |
| V2-142-WB-02 | P2 | `test_submission_confirm_view_dispatch_anonymous_redirects` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_142_SubmissionConfirmView_dispatch.py` | L337→L338 (Đúng) | Pass |
| V2-142-WB-03 | P3 | `test_submission_confirm_view_dispatch_without_perm_renders_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_142_SubmissionConfirmView_dispatch.py` | L337→L339 (Sai); L339→L342 (Đúng) | Pass |
