# V2-351 · `SubmissionDelete.action_object_name` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 331–334)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_351_SubmissionDelete_action_object_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-351-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → EXIT` | L332→L333 (Đúng); L332→L334 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-351-WB-01 | P1 | `test_submission_delete_action_object_name` | view = SubmissionDelete(); view.object = SimpleNamespace(title='My Talk'); view.use_confirm_dialog = True (+1 thiết lập) | assert view.action_object_name == 'My Talk'; assert view.action_object_name == '' | L332→L333 (Đúng); L332→L334 (Sai) | Pass |
