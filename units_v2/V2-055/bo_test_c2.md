# V2-055 · `FileCleanupMixin.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 221–243)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_055_FileCleanupMixin_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': 'lặp'}, {'from': 'B10', 'to': 'B12', 'label': 'thoát vòng lặp'}, {'from': 'B11', 'to': 'B10', 'label': ''}, {'from': 'B12', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B5', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'lặp'}, {'from': 'B5', 'to': 'B9', 'label': 'thoát vòng lặp'}, {'from': 'B6', 'to': 'B5', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B5', 'label': 'Sai'}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B8', 'to': 'B5', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-055-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 9 → 5 → 4 → 5 → 6 → 7 → 4 → 7 → 8 → 10 → 11 → 10 → 12 → EXIT` | L223→L228 (Sai); L234→L235 (lặp); L234→L240 (thoát vòng lặp); L235→L234 (Sai); L235→L236 (Đúng); L237→L234 (Sai); L237→L238 (Đúng); L241→L242 (lặp); L241→L243 (thoát vòng lặp) |
| P2 | V2-055-WB-02 | `START → 1 → 2 → EXIT` | L223→L226 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-055-WB-01 | P1 | `test_c2_all_field_comparison_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_055_FileCleanupMixin_save.py` | L223→L228 (Sai); L234→L235 (lặp); L234→L240 (thoát vòng lặp); L235→L234 (Sai); L235→L236 (Đúng); L237→L234 (Sai); L237→L238 (Đúng); L241→L242 (lặp); L241→L243 (thoát vòng lặp) | Pass |
| V2-055-WB-02 | P2 | `test_c2_adding_early_return` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_055_FileCleanupMixin_save.py` | L223→L226 (Đúng) | Pass |
