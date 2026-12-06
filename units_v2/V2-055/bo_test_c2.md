# V2-055 · `FileCleanupMixin.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 221–243)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_055_FileCleanupMixin_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-055-WB-01 | `START → 1 → 2 → EXIT` | L223→L226 (Đúng) |
| P2 | V2-055-WB-02 | `START → 1 → 3 → 4 → EXIT` | L223→L228 (Sai) |
| P3 | V2-055-WB-03 | `START → 1 → 3 → 5 → 6 → 10 → 11 → 13 → EXIT` | L223→L228 (Sai); L234→L240 (thoát vòng lặp); L241→L243 (thoát vòng lặp) |
| P4 | V2-055-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 10 → 11 → 12 → 11 → 13 → EXIT ; START → 1 → 3 → 5 → 6 → 7 → 8 → 6 → 10 → 11 → 12 → 11 → 13 → EXIT ; START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 6 → 10 → 11 → 12 → 11 → 13 → EXIT` | L223→L228 (Sai); L234→L235 (lặp); L234→L240 (thoát vòng lặp); L235→L234 (Sai); L235→L236 (Đúng); L237→L234 (Sai); L237→L238 (Đúng); L241→L242 (lặp); L241→L243 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-055-WB-01 | P1 | `test_c2_adding_early_return` | obj, cleanups = _build(('f1',), True, SimpleNamespace(), {}) | assert obj.save() == 'saved'; assert cleanups == [] | L223→L226 (Đúng) | Pass |
| V2-055-WB-02 | P2 | `test_c2_object_does_not_exist` | obj, cleanups = _build(('f1',), False, ObjectDoesNotExist(), {}) | assert obj.save() == 'saved'; assert cleanups == [] | L223→L228 (Sai) | Pass |
| V2-055-WB-03 | P3 | `test_c2_zero_file_fields_and_zero_old_files` | obj, cleanups = _build((), False, SimpleNamespace(), {}) | assert obj.save() == 'saved'; assert cleanups == [] | L223→L228 (Sai); L234→L240 (thoát vòng lặp); L241→L243 (thoát vòng lặp) | Pass |
| V2-055-WB-04 | P4 | `test_c2_all_field_comparison_branches` | pre = SimpleNamespace(empty_old=None, same_path=SimpleNamespace(path='/same'), cleared=Si…; new_vals = {'empty_old': SimpleNamespace(path='/new'), 'same_path': SimpleNamespace(path=…; obj, cleanups = _build(('empty_old'… | assert obj.save() == 'saved'; assert cleanups == [('changed', '/old')] | L223→L228 (Sai); L234→L235 (lặp); L234→L240 (thoát vòng lặp); L235→L234 (Sai); L235→L236 (Đúng); L237→L234 (Sai); L237→L238 (Đúng); L241→L242 (lặp); L241→L243 (thoát vòng lặp) | Pass |
