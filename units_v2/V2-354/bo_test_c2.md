# V2-354 · `SubmissionContent.new_speaker_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 608–614)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_354_SubmissionContent_new_speaker_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-354-WB-01 | `START → 1 → EXIT` | L609→thoát hàm (Sai) |
| P2 | V2-354-WB-02 | `START → 1 → 2 → EXIT` | L609→L610 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-354-WB-01 | P1 | `test_V2_354_c2_has_submission_returns_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_354_SubmissionContent_new_speaker_form.py` | L609→thoát hàm (Sai) | Pass |
| V2-354-WB-02 | P2 | `test_V2_354_c2_no_submission_post_and_get` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_354_SubmissionContent_new_speaker_form.py` | L609→L610 (Đúng) | Pass |
