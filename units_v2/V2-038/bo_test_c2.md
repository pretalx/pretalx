# V2-038 · `SubmissionStateChange.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 254–305)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_038_SubmissionStateChange_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B6', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': 'Đúng'}, {'from': 'B10', 'to': 'B12', 'label': 'Sai'}, {'from': 'B11', 'to': 'B12', 'label': ''}, {'from': 'B12', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B9', 'label': 'Sai'}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B12', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-038-WB-01 | `START → 1 → 2 → 4 → 6 → 7 → 9 → 10 → 14 → EXIT` | L256→L257 (Đúng); L257→L265 (Sai); L265→L268 (Sai); L275→L278 (Sai); L292→L305 (Sai) |
| P2 | V2-038-WB-02 | `START → 1 → 6 → 7 → 9 → 10 → 11 → 12 → 14 → EXIT` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L305 (Sai) |
| P3 | V2-038-WB-03 | `START → 1 → 6 → 7 → 8 → EXIT` | L256→L268 (Sai); L275→L276 (Đúng) |
| P4 | V2-038-WB-04 | `START → 1 → 2 → 4 → 5 → EXIT` | L256→L257 (Đúng); L257→L265 (Sai); L265→L266 (Đúng) |
| P5 | V2-038-WB-05 | `START → 1 → 2 → 3 → EXIT` | L256→L257 (Đúng); L257→L258 (Đúng) |
| P6 | V2-038-WB-06 | `START → 1 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → EXIT` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L299 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-038-WB-01 | P1 | `test_c2_L256_true_L265_false_L275_false_L292_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_038_SubmissionStateChange_form_valid.py` | L256→L257 (Đúng); L257→L265 (Sai); L265→L268 (Sai); L275→L278 (Sai); L292→L305 (Sai) | Pass |
| V2-038-WB-02 | P2 | `test_c2_L292_true_L298_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_038_SubmissionStateChange_form_valid.py` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L305 (Sai) | Pass |
| V2-038-WB-03 | P3 | `test_c2_L256_false_L275_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_038_SubmissionStateChange_form_valid.py` | L256→L268 (Sai); L275→L276 (Đúng) | Pass |
| V2-038-WB-04 | P4 | `test_c2_L256_true_L257_false_L265_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_038_SubmissionStateChange_form_valid.py` | L256→L257 (Đúng); L257→L265 (Sai); L265→L266 (Đúng) | Pass |
| V2-038-WB-05 | P5 | `test_c2_L256_true_L257_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_038_SubmissionStateChange_form_valid.py` | L256→L257 (Đúng); L257→L258 (Đúng) | Pass |
| V2-038-WB-06 | P6 | `test_c2_L292_true_L298_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_038_SubmissionStateChange_form_valid.py` | L256→L268 (Sai); L275→L278 (Sai); L292→L293 (Đúng); L298→L299 (Đúng) | Pass |
