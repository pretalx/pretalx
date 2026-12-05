# V2-094 · `ScheduleData.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 34–50)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_094_ScheduleData___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-094-WB-01 | `START → 1 → 3 → 5 → 7 → EXIT` | L43→L45 (Sai); L45→L47 (Sai); L47→L49 (Sai); L49→thoát hàm (Sai) |
| P2 | V2-094-WB-02 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → EXIT` | L43→L44 (Đúng); L45→L46 (Đúng); L47→L48 (Đúng); L49→L50 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-094-WB-01 | P1 | `test_c2_all_branches_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_094_ScheduleData___init.py` | L43→L45 (Sai); L45→L47 (Sai); L47→L49 (Sai); L49→thoát hàm (Sai) | Pass |
| V2-094-WB-02 | P2 | `test_c2_all_branches_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_094_ScheduleData___init.py` | L43→L44 (Đúng); L45→L46 (Đúng); L47→L48 (Đúng); L49→L50 (Đúng) | Pass |
