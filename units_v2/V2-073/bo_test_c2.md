# V2-073 · `get_image_for_model` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/image.py` (dòng 244–264)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_073_get_image_for_model.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B7', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-073-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 11 → EXIT` | L251→L253 (Sai); L255→L257 (Sai); L257→L258 (Đúng); L262→L264 (Sai) |
| P2 | V2-073-WB-02 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 10 → EXIT` | L251→L253 (Sai); L255→L257 (Sai); L257→L261 (Sai); L262→L263 (Đúng) |
| P3 | V2-073-WB-03 | `START → 1 → 3 → 4 → 5 → 9 → 11 → EXIT` | L251→L253 (Sai); L255→L256 (Đúng); L262→L264 (Sai) |
| P4 | V2-073-WB-04 | `START → 1 → 2 → EXIT` | L251→L252 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-073-WB-01 | P1 | `test_c2_answer_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_073_get_image_for_model.py` | L251→L253 (Sai); L255→L257 (Sai); L257→L258 (Đúng); L262→L264 (Sai) | Pass |
| V2-073-WB-02 | P2 | `test_c2_event_not_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_073_get_image_for_model.py` | L251→L253 (Sai); L255→L257 (Sai); L257→L261 (Sai); L262→L263 (Đúng) | Pass |
| V2-073-WB-03 | P3 | `test_c2_submission_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_073_get_image_for_model.py` | L251→L253 (Sai); L255→L256 (Đúng); L262→L264 (Sai) | Pass |
| V2-073-WB-04 | P4 | `test_c2_unknown_model_returns_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_073_get_image_for_model.py` | L251→L252 (Đúng) | Pass |
