# V2-159 · `TableSerializer.locale` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 73–79)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_159_TableSerializer_locale.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-159-WB-01 | `START → 1 → 3 → 5 → EXIT` | L75→L77 (Sai); L77→L79 (Sai) |
| P2 | V2-159-WB-02 | `START → 1 → 2 → EXIT` | L75→L76 (Đúng) |
| P3 | V2-159-WB-03 | `START → 1 → 3 → 4 → EXIT` | L75→L77 (Sai); L77→L78 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-159-WB-01 | P1 | `test_c2_l77_false_all_locales_disabled` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_159_TableSerializer_locale.py` | L75→L77 (Sai); L77→L79 (Sai) | Pass |
| V2-159-WB-02 | P2 | `test_c2_l75_true_locale_in_event_locales` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_159_TableSerializer_locale.py` | L75→L76 (Đúng) | Pass |
| V2-159-WB-03 | P3 | `test_c2_l77_true_all_locales_with_all_locales_constant` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_159_TableSerializer_locale.py` | L75→L77 (Sai); L77→L78 (Đúng) | Pass |
