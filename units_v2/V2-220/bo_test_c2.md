# V2-220 · `ScheduleViewSet.redirect_version` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 143–156)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_220_ScheduleViewSet_redirect_version.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-220-WB-01 | `START → 1 → 3 → EXIT` | L150→L152 (Sai) |
| P2 | V2-220-WB-02 | `START → 1 → 2 → EXIT` | L150→L151 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-220-WB-01 | P1 | `test_v2_220_c2_branch_l150_false_returns_url` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_220_ScheduleViewSet_redirect_version.py` | L150→L152 (Sai) | Pass |
| V2-220-WB-02 | P2 | `test_v2_220_c2_branch_l150_true_no_perm` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_220_ScheduleViewSet_redirect_version.py` | L150→L151 (Đúng) | Pass |
