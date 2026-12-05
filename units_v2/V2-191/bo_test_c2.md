# V2-191 · `TalkSlot.id_suffix` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 220–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_191_TalkSlot_id_suffix.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-191-WB-01 | `START → 1 → 3 → 4 → 5 → EXIT` | L221→L223 (Sai); L228→L229 (Đúng) |
| P2 | V2-191-WB-02 | `START → 1 → 2 → EXIT` | L221→L222 (Đúng) |
| P3 | V2-191-WB-03 | `START → 1 → 3 → 4 → 6 → EXIT` | L221→L223 (Sai); L228→L230 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-191-WB-01 | P1 | `test_V2_191_C2_02_flag_true_single_slot` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_191_TalkSlot_id_suffix.py` | L221→L223 (Sai); L228→L229 (Đúng) | Pass |
| V2-191-WB-02 | P2 | `test_V2_191_C2_01_flag_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_191_TalkSlot_id_suffix.py` | L221→L222 (Đúng) | Pass |
| V2-191-WB-03 | P3 | `test_V2_191_C2_03_flag_true_multiple_slots` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_191_TalkSlot_id_suffix.py` | L221→L223 (Sai); L228→L230 (Sai) | Pass |
