# V2-144 · `PretalxExceptionReporter.user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/exceptions.py` (dòng 58–64)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_144_PretalxExceptionReporter_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-144-WB-01 | `START → 1 → 3 → 4 → EXIT` | L60→L62 (Sai); L62→L63 (Đúng) |
| P2 | V2-144-WB-02 | `START → 1 → 3 → 5 → EXIT` | L60→L62 (Sai); L62→L64 (Sai) |
| P3 | V2-144-WB-03 | `START → 1 → 2 → EXIT` | L60→L61 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-144-WB-01 | P1 | `test_c2_anonymous_user` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_144_PretalxExceptionReporter_user.py` | L60→L62 (Sai); L62→L63 (Đúng) | Pass |
| V2-144-WB-02 | P2 | `test_c2_authenticated_user` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_144_PretalxExceptionReporter_user.py` | L60→L62 (Sai); L62→L64 (Sai) | Pass |
| V2-144-WB-03 | P3 | `test_c2_no_user_returns_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_144_PretalxExceptionReporter_user.py` | L60→L61 (Đúng) | Pass |
