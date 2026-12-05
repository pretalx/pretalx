# V2-049 · `AvailabilitiesField.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 643–667)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_049_AvailabilitiesField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': 'Đúng'}, {'from': 'B10', 'to': 'B12', 'label': 'Sai'}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B12', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': ''}, {'from': 'B8', 'to': 'B10', 'label': 'thoát vòng lặp'}, {'from': 'B8', 'to': 'B9', 'label': 'lặp'}, {'from': 'B9', 'to': 'B8', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-049-WB-01 | `START → 1 → 2 → 3 → 4 → 6 → 8 → 9 → 10 → 9 → 11 → 13 → EXIT` | L644→L645 (Đúng); L646→L647 (Đúng); L649→L654 (Sai); L657→L658 (lặp); L657→L661 (thoát vòng lặp); L661→L667 (Sai) |
| P2 | V2-049-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L644→L646 (Sai); L646→L648 (Sai); L649→L652 (Đúng) |
| P3 | V2-049-WB-03 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 11 → 12 → EXIT` | L644→L646 (Sai); L646→L647 (Đúng); L649→L654 (Sai); L657→L661 (thoát vòng lặp); L661→L662 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-049-WB-01 | P1 | `test_c2_list_with_2_items` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_049_AvailabilitiesField_clean.py` | L644→L645 (Đúng); L646→L647 (Đúng); L649→L654 (Sai); L657→L658 (lặp); L657→L661 (thoát vòng lặp); L661→L667 (Sai) | Pass |
| V2-049-WB-02 | P2 | `test_c2_str_empty_returns_empty_list` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_049_AvailabilitiesField_clean.py` | L644→L646 (Sai); L646→L648 (Sai); L649→L652 (Đúng) | Pass |
| V2-049-WB-03 | P3 | `test_c2_dict_empty_required_raises` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_049_AvailabilitiesField_clean.py` | L644→L646 (Sai); L646→L647 (Đúng); L649→L654 (Sai); L657→L661 (thoát vòng lặp); L661→L662 (Đúng) | Pass |
