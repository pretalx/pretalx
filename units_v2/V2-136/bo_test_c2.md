# V2-136 · `ScheduleViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 98–106)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_136_ScheduleViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-136-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L99→L101 (Sai); L104→L106 (Sai) |
| P2 | V2-136-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L99→L101 (Sai); L104→L105 (Đúng) |
| P3 | V2-136-WB-03 | `START → 1 → 2 → EXIT` | L99→L100 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-136-WB-01 | P1 | `test_V2_136_C2_branch_L99_false_L104_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_136_ScheduleViewSet_get_queryset.py` | L99→L101 (Sai); L104→L106 (Sai) | Pass |
| V2-136-WB-02 | P2 | `test_V2_136_C2_branch_L99_false_L104_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_136_ScheduleViewSet_get_queryset.py` | L99→L101 (Sai); L104→L105 (Đúng) | Pass |
| V2-136-WB-03 | P3 | `test_V2_136_C2_branch_L99_true_no_event` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_136_ScheduleViewSet_get_queryset.py` | L99→L100 (Đúng) | Pass |
