# V2-052 · `Command.build_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 54–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_052_Command_build_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B12', 'to': 'B13', 'label': ''}, {'from': 'B13', 'to': 'B14', 'label': 'lặp'}, {'from': 'B13', 'to': 'B15', 'label': 'thoát vòng lặp'}, {'from': 'B14', 'to': 'B13', 'label': ''}, {'from': 'B15', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'khớp'}, {'from': 'B3', 'to': 'B5', 'label': 'không khớp'}, {'from': 'B4', 'to': 'B10', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'khớp'}, {'from': 'B5', 'to': 'B7', 'label': 'không khớp'}, {'from': 'B6', 'to': 'B10', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'khớp'}, {'from': 'B7', 'to': 'B9', 'label': 'không khớp'}, {'from': 'B8', 'to': 'B10', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-052-WB-01 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 11 → 12 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L72 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) |
| P2 | V2-052-WB-02 | `START → 1 → 3 → 4 → 5 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L68 (khớp); L106→L112 (thoát vòng lặp) |
| P3 | V2-052-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 11 → 12 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L69 (không khớp); L69→L70 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) |
| P4 | V2-052-WB-04 | `START → 1 → 3 → 4 → 6 → 8 → 10 → 11 → 12 → 11 → 13 → EXIT` | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L73 (không khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) |
| P5 | V2-052-WB-05 | `START → 1 → 2 → EXIT` | L56→L57 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-052-WB-01 | P1 | `test_c2_all_stages_and_track_loops[over-expected_date2-2]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_052_Command_build_event.py` | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L72 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) | Pass |
| V2-052-WB-02 | P2 | `test_c2_all_stages_and_track_loops[cfp-expected_date0-0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_052_Command_build_event.py` | L56→L63 (Sai); L67→L68 (khớp); L106→L112 (thoát vòng lặp) | Pass |
| V2-052-WB-03 | P3 | `test_c2_all_stages_and_track_loops[review-expected_date1-1]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_052_Command_build_event.py` | L56→L63 (Sai); L67→L69 (không khớp); L69→L70 (khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) | Pass |
| V2-052-WB-04 | P4 | `test_c2_all_stages_and_track_loops[schedule-expected_date3-2]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_052_Command_build_event.py` | L56→L63 (Sai); L67→L69 (không khớp); L69→L71 (không khớp); L71→L73 (không khớp); L106→L107 (lặp); L106→L112 (thoát vòng lặp) | Pass |
| V2-052-WB-05 | P5 | `test_c2_no_admins_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_052_Command_build_event.py` | L56→L57 (Đúng) | Pass |
