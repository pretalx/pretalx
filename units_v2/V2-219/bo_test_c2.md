# V2-219 · `ReviewViewSet.get_unversioned_serializer_class` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/review.py` (dòng 96–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-219-WB-01 | `START → 1 → 3 → EXIT` | L97→L99 (Sai) |
| P2 | V2-219-WB-02 | `START → 1 → 2 → EXIT` | L97→L98 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-219-WB-01 | P1 | `test_V2_219_C2_branch_L97_false_safe_method_returns_read_serializer` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py` | L97→L99 (Sai) | Pass |
| V2-219-WB-02 | P2 | `test_V2_219_C2_branch_L97_true_unsafe_method_returns_write_serializer` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py` | L97→L98 (Đúng) | Pass |
