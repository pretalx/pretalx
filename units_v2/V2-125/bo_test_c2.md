# V2-125 · `copy_slot` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/slot.py` (dòng 66–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_125_copy_slot.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B6', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B2', 'label': ''}, {'from': 'B5', 'to': 'B2', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'B8', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-125-WB-01 | `START → 1 → 2 → 1 → 5 → 2 → 3 → 2 → 4 → 5 → 6 → EXIT` | L69→L70 (lặp); L69→L73 (thoát vòng lặp); L70→L71 (Đúng); L70→L72 (Sai); L73→L74 (Đúng) |
| P2 | V2-125-WB-02 | `START → 1 → 5 → 7 → EXIT` | L69→L73 (thoát vòng lặp); L73→L75 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-125-WB-01 | P1 | `test_c2_skip_id_and_schedule_and_copy_regular_fields_with_save` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_125_copy_slot.py` | L69→L70 (lặp); L69→L73 (thoát vòng lặp); L70→L71 (Đúng); L70→L72 (Sai); L73→L74 (Đúng) | Pass |
| V2-125-WB-02 | P2 | `test_c2_zero_fields_no_save` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_125_copy_slot.py` | L69→L73 (thoát vòng lặp); L73→L75 (Sai) | Pass |
