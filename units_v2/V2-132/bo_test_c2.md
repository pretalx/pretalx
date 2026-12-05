# V2-132 · `PretalxSerializer.get_with_fallback` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 117–126)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_132_PretalxSerializer_get_with_fallback.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-132-WB-01 | `START → 1 → 3 → EXIT` | L123→L125 (Sai); L125→thoát hàm (Sai) |
| P2 | V2-132-WB-02 | `START → 1 → 3 → 4 → EXIT` | L123→L125 (Sai); L125→L126 (Đúng) |
| P3 | V2-132-WB-03 | `START → 1 → 2 → EXIT` | L123→L124 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-132-WB-01 | P1 | `test_V2_132_C2_branch_L123_false_L125_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_132_PretalxSerializer_get_with_fallback.py` | L123→L125 (Sai); L125→thoát hàm (Sai) | Pass |
| V2-132-WB-02 | P2 | `test_V2_132_C2_branch_L123_false_L125_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_132_PretalxSerializer_get_with_fallback.py` | L123→L125 (Sai); L125→L126 (Đúng) | Pass |
| V2-132-WB-03 | P3 | `test_V2_132_C2_branch_L123_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_132_PretalxSerializer_get_with_fallback.py` | L123→L124 (Đúng) | Pass |
