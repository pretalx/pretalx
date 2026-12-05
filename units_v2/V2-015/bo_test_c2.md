# V2-015 · `AnswerCreateSerializer.validate` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 355–388)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_015_AnswerCreateSerializer_validate.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B7', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': 'Đúng'}, {'from': 'B10', 'to': 'B12', 'label': 'Sai'}, {'from': 'B11', 'to': 'B9', 'label': ''}, {'from': 'B12', 'to': 'B13', 'label': 'Đúng'}, {'from': 'B12', 'to': 'B9', 'label': 'Sai'}, {'from': 'B13', 'to': 'EXIT', 'label': ''}, {'from': 'B14', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'lặp'}, {'from': 'B4', 'to': 'B7', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B4', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'lặp'}, {'from': 'B9', 'to': 'B14', 'label': 'thoát vòng lặp'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-015-WB-01 | `START → 1 → 2 → 3 → 5 → 6 → 5 → 8 → 6 → 5 → 9 → 11 → 12 → 11 → 16 → 12 → 13 → 12 → 14 → 11 → EXIT` | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L366→L374 (thoát vòng lặp); L367→L366 (Sai); L376→L380 (Sai); L380→L381 (lặp); L380→L388 (thoát vòng lặp); L381→L382 (Đúng); L381→L383 (Sai); L383→L380 (Sai) |
| P2 | V2-015-WB-02 | `START → 1 → 8 → 9 → 10 → EXIT` | L358→L374 (Sai); L376→L377 (Đúng) |
| P3 | V2-015-WB-03 | `START → 1 → 8 → 9 → 11 → 12 → 14 → 15 → EXIT` | L358→L374 (Sai); L376→L380 (Sai); L380→L381 (lặp); L381→L383 (Sai); L383→L384 (Đúng) |
| P4 | V2-015-WB-04 | `START → 1 → 2 → 3 → 5 → 6 → 5 → 6 → 7 → EXIT` | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L367→L366 (Sai); L367→L368 (Đúng) |
| P5 | V2-015-WB-05 | `START → 1 → 2 → 3 → 4 → EXIT` | L358→L359 (Đúng); L360→L361 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-015-WB-01 | P1 | `test_c2_L358_true_L366_exit_L376_false_L380_loop_and_exit` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_015_AnswerCreateSerializer_validate.py` | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L366→L374 (thoát vòng lặp); L367→L366 (Sai); L376→L380 (Sai); L380→L381 (lặp); L380→L388 (thoát vòng lặp); L381→L382 (Đúng); L381→L383 (Sai); L383→L380 (Sai) | Pass |
| V2-015-WB-02 | P2 | `test_c2_L358_false_L376_true_missing_required_target` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_015_AnswerCreateSerializer_validate.py` | L358→L374 (Sai); L376→L377 (Đúng) | Pass |
| V2-015-WB-03 | P3 | `test_c2_L358_false_L383_true_other_target_set` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_015_AnswerCreateSerializer_validate.py` | L358→L374 (Sai); L376→L380 (Sai); L380→L381 (lặp); L381→L383 (Sai); L383→L384 (Đúng) | Pass |
| V2-015-WB-04 | P4 | `test_c2_L358_true_L360_false_L366_loop_L367_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_015_AnswerCreateSerializer_validate.py` | L358→L359 (Đúng); L360→L366 (Sai); L366→L367 (lặp); L367→L366 (Sai); L367→L368 (Đúng) | Pass |
| V2-015-WB-05 | P5 | `test_c2_L358_true_L360_true_missing_options` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_015_AnswerCreateSerializer_validate.py` | L358→L359 (Đúng); L360→L361 (Đúng) | Pass |
