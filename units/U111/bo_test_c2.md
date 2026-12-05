# U111 · `SubmissionInfoForm._prefill_initial` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 78–94)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U111_SubmissionInfoForm__prefill_initial.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U111-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → EXIT` | L82→L83 (Đúng); L82→L91 (Sai); L91→L92 (Đúng); L91→L93 (Sai); L93→L94 (Đúng); L93→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U111-WB-01 | P1 | Kịch bản dựng trong test: submission info form prefill initial branches | assert initial_new == { "submission_type": "code-type", "track": "code-track", "content_locale": "de", }; assert initial_existing == { "submission_type": "initial-type", "content_locale": "de", }; assert initial_filled == {"submission_type": "keep", "content_locale": "fr"} | L82→L83 (Đúng); L82→L91 (Sai); L91→L92 (Đúng); L91→L93 (Sai); L93→L94 (Đúng); L93→thoát hàm (Sai) | Pass |
