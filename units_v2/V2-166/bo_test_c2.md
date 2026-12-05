# V2-166 · `redirect_view` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/redirect.py` (dòng 31–51)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_166_redirect_view.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B4', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-166-WB-01 | `START → 1 → 3 → 4 → EXIT` | L40→L43 (Sai); L43→L44 (Đúng) |
| P2 | V2-166-WB-02 | `START → 1 → 3 → 5 → EXIT` | L40→L43 (Sai); L43→L51 (Sai) |
| P3 | V2-166-WB-03 | `START → 1 → 2 → EXIT` | L40→L41 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-166-WB-01 | P1 | `test_c2_branch_allowed_scheme_not_samesite` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_166_redirect_view.py` | L40→L43 (Sai); L43→L44 (Đúng) | Pass |
| V2-166-WB-02 | P2 | `test_c2_branch_allowed_scheme_samesite` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_166_redirect_view.py` | L40→L43 (Sai); L43→L51 (Sai) | Pass |
| V2-166-WB-03 | P3 | `test_c2_branch_disallowed_scheme` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_166_redirect_view.py` | L40→L41 (Đúng) | Pass |
