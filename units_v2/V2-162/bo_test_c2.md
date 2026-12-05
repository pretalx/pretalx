# V2-162 · `conditional_cache_page` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/cache.py` (dòng 27–68)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_162_conditional_cache_page.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-162-WB-01 | `START → 1 → 3 → 5 → EXIT` | L49→L51 (Sai); L51→L54 (Sai) |
| P2 | V2-162-WB-02 | `START → 1 → 2 → EXIT` | L49→L50 (Đúng) |
| P3 | V2-162-WB-03 | `START → 1 → 3 → 4 → EXIT` | L49→L51 (Sai); L51→L52 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-162-WB-01 | P1 | `test_c2_l51_false_condition_is_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_162_conditional_cache_page.py` | L49→L51 (Sai); L51→L54 (Sai) | Pass |
| V2-162-WB-02 | P2 | `test_c2_l49_true_non_get_method` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_162_conditional_cache_page.py` | L49→L50 (Đúng) | Pass |
| V2-162-WB-03 | P3 | `test_c2_l51_true_condition_returns_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_162_conditional_cache_page.py` | L49→L51 (Sai); L51→L52 (Đúng) | Pass |
