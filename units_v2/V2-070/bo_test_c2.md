# V2-070 · `PretalxSerializer.get_extra_flex_field` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 139–155)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_070_PretalxSerializer_get_extra_flex_field.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B9', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'lặp'}, {'from': 'B5', 'to': 'B8', 'label': 'thoát vòng lặp'}, {'from': 'B6', 'to': 'B5', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B5', 'label': ''}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-070-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 8 → 6 → 5 → 6 → 7 → EXIT` | L140→L143 (Sai); L143→L144 (Đúng); L149→L150 (lặp); L149→L152 (thoát vòng lặp); L150→L149 (Sai); L150→L151 (Đúng) |
| P2 | V2-070-WB-02 | `START → 1 → 3 → 9 → EXIT` | L140→L143 (Sai); L143→L155 (Sai) |
| P3 | V2-070-WB-03 | `START → 1 → 2 → EXIT` | L140→L141 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-070-WB-01 | P1 | `test_c2_build_serializer_covers_loop_and_both_inner_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_070_PretalxSerializer_get_extra_flex_field.py` | L140→L143 (Sai); L143→L144 (Đúng); L149→L150 (lặp); L149→L152 (thoát vòng lặp); L150→L149 (Sai); L150→L151 (Đúng) | Pass |
| V2-070-WB-02 | P2 | `test_c2_cached_serializer_returned` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_070_PretalxSerializer_get_extra_flex_field.py` | L140→L143 (Sai); L143→L155 (Sai) | Pass |
| V2-070-WB-03 | P3 | `test_c2_not_in_expand_returns_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_070_PretalxSerializer_get_extra_flex_field.py` | L140→L141 (Đúng) | Pass |
