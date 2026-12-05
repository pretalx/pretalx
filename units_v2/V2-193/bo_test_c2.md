# V2-193 · `search_speakers` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 81–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_193_search_speakers.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'lặp'}, {'from': 'B4', 'to': 'B6', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B4', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-193-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 6 → EXIT` | L83→L85 (Sai); L86→L87 (lặp); L86→L88 (thoát vòng lặp) |
| P2 | V2-193-WB-02 | `START → 1 → 2 → 4 → 5 → 4 → 6 → EXIT` | L83→L84 (Đúng); L86→L87 (lặp); L86→L88 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-193-WB-01 | P1 | `test_search_speakers_include_email_false_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_193_search_speakers.py` | L83→L85 (Sai); L86→L87 (lặp); L86→L88 (thoát vòng lặp) | Pass |
| V2-193-WB-02 | P2 | `test_search_speakers_include_email_true_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_193_search_speakers.py` | L83→L84 (Đúng); L86→L87 (lặp); L86→L88 (thoát vòng lặp) | Pass |
