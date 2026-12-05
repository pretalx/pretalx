# U196 · `SubmissionInfoForm._configure_submission_types` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 139–156)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U196_SubmissionInfoForm__configure_submission_types.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U196-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → EXIT` | L140→L142 (Đúng); L140→L143 (Sai); L146→L147 (Đúng); L146→L150 (Sai); L151→L156 (Đúng); L151→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U196-WB-01 | P1 | Kịch bản dựng trong test: submission info form configure submission types branches | assert form.fields["submission_type"].widget.description_field is None; assert form.fields["submission_type"].disabled is True; assert bound_calls == [("submission_type", False)]; … (+2 assert) | L140→L142 (Đúng); L140→L143 (Sai); L146→L147 (Đúng); L146→L150 (Sai); L151→L156 (Đúng); L151→thoát hàm (Sai) | Pass |
