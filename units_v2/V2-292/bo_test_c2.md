# V2-292 · `BaseEventExtraLinkFormSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 424–427)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-292-WB-01 | `START → 1 → 3 → EXIT` | L425→L427 (Sai) |
| P2 | V2-292-WB-02 | `START → 1 → 2 → EXIT` | L425→L426 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-292-WB-01 | P1 | `test_V2_292_C2_branch_L425_false_hasattr` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py` | L425→L427 (Sai) | Pass |
| V2-292-WB-02 | P2 | `test_V2_292_C2_branch_L425_true_not_hasattr` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_292_BaseEventExtraLinkFormSet_get_queryset.py` | L425→L426 (Đúng) | Pass |
