# V2-139 · `FormFlowStep.get_files` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 241–260)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_139_FormFlowStep_get_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-139-WB-01 | `START → 1 → 2 → 5 → 7 → EXIT` | L245→L257 (thoát vòng lặp); L257→L260 (Sai) |
| P2 | V2-139-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → 7 → EXIT` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L260 (Sai) |
| P3 | V2-139-WB-03 | `START → 1 → 2 → 3 → 2 → 5 → 6 → 7 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → 6 → 7 → EXIT` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L258 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-139-WB-01 | P1 | `test_c2_loop_zero_iterations_and_no_dropped` | step = SimpleNamespace(identifier='info', cfp_session={'files': {}}, file_storage=SimpleN… | assert FormFlowStep.get_files(step) is None; assert 'info' not in step.cfp_session['files'] | L245→L257 (thoát vòng lặp); L257→L260 (Sai) | Pass |
| V2-139-WB-02 | P2 | `test_c2_loop_one_iteration_valid_no_dropped` | original = {'f1': {'tmp_name': 't1', 'name': 'a.txt', 'size': 3}}; step = SimpleNamespace(identifier='info', cfp_session={'files': {'info': original}}, file…; res = FormFlowStep.get_files(step) | assert isinstance(res['f1'], UploadedFile); assert step.cfp_session['files']['info'] is original | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L260 (Sai) | Pass |
| V2-139-WB-03 | P3 | `test_c2_loop_two_iterations_with_file_not_found_and_dropped_true` | step = SimpleNamespace(identifier='info', cfp_session={'files': {'info': {'keep': {'tmp_n…; res = FormFlowStep.get_files(step) | assert list(res.keys()) == ['keep']; assert list(step.cfp_session['files']['info'].keys()) == ['keep'] | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L258 (Đúng) | Pass |
