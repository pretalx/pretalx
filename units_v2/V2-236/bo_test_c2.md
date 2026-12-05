# V2-236 · `url_info` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/context_processors.py` (dòng 25–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_236_url_info.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B5', 'label': 'Sai'}, {'from': 'B2', 'to': 'B4', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-236-WB-01 | `START → 1 → 3 → EXIT` | L26→L36 (Sai) |
| P2 | V2-236-WB-02 | `START → 1 → 2 → EXIT` | L26→L31 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-236-WB-01 | P1 | `test_V2_236_C2_branch_L26_false_returns_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_236_url_info.py` | L26→L36 (Sai) | Pass |
| V2-236-WB-02 | P2 | `test_V2_236_C2_branch_L26_true_resolve_http404` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_236_url_info.py` | L26→L31 (Đúng) | Pass |
