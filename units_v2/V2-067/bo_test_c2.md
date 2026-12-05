# V2-067 · `task_export_schedule_html` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/tasks.py` (dòng 18–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_067_task_export_schedule_html.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'B8', 'to': 'B9', 'label': 'Đúng'}, {'from': 'B8', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-067-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 10 → 11 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) |
| P2 | V2-067-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 8 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L40 (Đúng) |
| P3 | V2-067-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L27→L31 (Sai); L32→L33 (Đúng) |
| P4 | V2-067-WB-04 | `START → 1 → 2 → EXIT` | L27→L28 (Đúng) |
| P5 | V2-067-WB-05 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 10 → EXIT` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-067-WB-01 | P1 | `test_c2_cached_file_success` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_067_task_export_schedule_html.py` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→L46 (Đúng) | Pass |
| V2-067-WB-02 | P2 | `test_c2_cached_file_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_067_task_export_schedule_html.py` | L27→L31 (Sai); L32→L38 (Sai); L39→L40 (Đúng) | Pass |
| V2-067-WB-03 | P3 | `test_c2_event_no_schedule` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_067_task_export_schedule_html.py` | L27→L31 (Sai); L32→L33 (Đúng) | Pass |
| V2-067-WB-04 | P4 | `test_c2_event_not_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_067_task_export_schedule_html.py` | L27→L28 (Đúng) | Pass |
| V2-067-WB-05 | P5 | `test_c2_no_cached_file_exports_and_returns_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_067_task_export_schedule_html.py` | L27→L31 (Sai); L32→L38 (Sai); L39→L43 (Sai); L45→thoát hàm (Sai) | Pass |
