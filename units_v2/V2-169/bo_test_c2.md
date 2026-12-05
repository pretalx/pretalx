# V2-169 · `EventForm.clean_custom_domain` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 277–291)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_169_EventForm_clean_custom_domain.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-169-WB-01 | `START → 1 → 3 → 4 → 5 → EXIT` | L281→L283 (Sai); L285→L286 (Đúng) |
| P2 | V2-169-WB-02 | `START → 1 → 3 → 4 → 6 → EXIT` | L281→L283 (Sai); L285→L291 (Sai) |
| P3 | V2-169-WB-03 | `START → 1 → 2 → EXIT` | L281→L282 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-169-WB-01 | P1 | `test_c2_branch_changed_not_pointing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_169_EventForm_clean_custom_domain.py` | L281→L283 (Sai); L285→L286 (Đúng) | Pass |
| V2-169-WB-02 | P2 | `test_c2_branch_changed_pointing_or_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_169_EventForm_clean_custom_domain.py` | L281→L283 (Sai); L285→L291 (Sai) | Pass |
| V2-169-WB-03 | P3 | `test_c2_branch_unchanged` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_169_EventForm_clean_custom_domain.py` | L281→L282 (Đúng) | Pass |
