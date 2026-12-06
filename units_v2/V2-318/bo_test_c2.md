# V2-318 · `SubmissionValuesMixin.get_filter_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 178–183)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_318_SubmissionValuesMixin_get_filter_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-318-WB-01 | `START → 1 → 3 → EXIT` | L181→L183 (Sai) |
| P2 | V2-318-WB-02 | `START → 1 → 2 → EXIT` | L181→L182 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-318-WB-01 | P1 | `test_submission_values_mixin_get_filter_options[None-False-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_318_SubmissionValuesMixin_get_filter_options.py` | L181→L183 (Sai) | Pass |
| V2-318-WB-02 | P2 | `test_submission_values_mixin_get_filter_options[user3-True-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_318_SubmissionValuesMixin_get_filter_options.py` | L181→L182 (Đúng) | Pass |
