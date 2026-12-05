# U296 · `SubmissionDelete.action_text` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 337–346)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U296_SubmissionDelete_action_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U296-WB-01 | `START → 1 → 3 → EXIT` | L340→L346 (Sai) |
| P2 | U296-WB-02 | `START → 1 → 2 → EXIT` | L340→L341 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U296-WB-01 | P1 | current_slots=None; is_scheduled=False | assert "part of the current schedule" in result; assert result == str(submission_views.phrases.base.delete_warning) | L340→L346 (Sai) | Pass |
| U296-WB-02 | P2 | current_slots=namespace(exists=<function <lambda> at 0x00000229EAF6B880>); is_scheduled=True | assert "part of the current schedule" in result; assert result == str(submission_views.phrases.base.delete_warning) | L340→L341 (Đúng) | Pass |
