# V2-209 · `api_exception_handler` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/exceptions.py` (dòng 13–17)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_209_api_exception_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-209-WB-01 | `START → 1 → 3 → EXIT` | L14→L17 (Sai) |
| P2 | V2-209-WB-02 | `START → 1 → 2 → EXIT` | L14→L15 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-209-WB-01 | P1 | `test_V2_209_C2_branch_L14_false_non_api_exception_skips_log` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_209_api_exception_handler.py` | L14→L17 (Sai) | Pass |
| V2-209-WB-02 | P2 | `test_V2_209_C2_branch_L14_true_api_exception_logs_and_delegates` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_209_api_exception_handler.py` | L14→L15 (Đúng) | Pass |
