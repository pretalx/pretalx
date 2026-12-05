# V2-282 · `has_event_access_perm` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 153–157)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_282_has_event_access_perm.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-282-WB-01 | `START → 1 → 3 → EXIT` | L154→L156 (Sai) |
| P2 | V2-282-WB-02 | `START → 1 → 2 → EXIT` | L154→L155 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-282-WB-01 | P1 | `test_c2_branch_request_user_has_perm_false_fallback_cases` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_282_has_event_access_perm.py` | L154→L156 (Sai) | Pass |
| V2-282-WB-02 | P2 | `test_c2_branch_request_user_has_perm_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_282_has_event_access_perm.py` | L154→L155 (Đúng) | Pass |
