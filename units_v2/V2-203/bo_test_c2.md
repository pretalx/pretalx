# V2-203 · `ScheduleMixin.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 79–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_203_ScheduleMixin_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B4', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-203-WB-01 | `START → 1 → 3 → EXIT` | L80→L91 (Sai) |
| P2 | V2-203-WB-02 | `START → 1 → 2 → EXIT` | L80→L81 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-203-WB-01 | P1 | `test_c2_version_absent_calls_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_203_ScheduleMixin_dispatch.py` | L80→L91 (Sai) | Pass |
| V2-203-WB-02 | P2 | `test_c2_version_present_no_reverse_match` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_203_ScheduleMixin_dispatch.py` | L80→L81 (Đúng) | Pass |
