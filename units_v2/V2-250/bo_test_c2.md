# V2-250 · `get_language_from_user` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/locale.py` (dòng 41–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_250_get_language_from_user.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-250-WB-01 | `START → 1 → EXIT` | L42→thoát hàm (Sai) |
| P2 | V2-250-WB-02 | `START → 1 → 2 → EXIT` | L42→L43 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-250-WB-01 | P1 | `test_v2_250_c2_branch_false_unauthenticated` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_250_get_language_from_user.py` | L42→thoát hàm (Sai) | Pass |
| V2-250-WB-02 | P2 | `test_v2_250_c2_branch_true_authenticated` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_250_get_language_from_user.py` | L42→L43 (Đúng) | Pass |
