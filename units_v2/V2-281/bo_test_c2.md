# V2-281 · `get_htmx_current_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/helpers.py` (dòng 35–42)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_281_get_htmx_current_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-281-WB-01 | `START → 1 → 2 → EXIT` | L37→L40 (Đúng) |
| P2 | V2-281-WB-02 | `START → 1 → 3 → EXIT` | L37→L41 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-281-WB-01 | P1 | `test_c2_branch_invalid_disallowed_host_or_scheme` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_281_get_htmx_current_url.py` | L37→L40 (Đúng) | Pass |
| V2-281-WB-02 | P2 | `test_c2_branch_valid_url_without_and_with_query` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_281_get_htmx_current_url.py` | L37→L41 (Sai) | Pass |
