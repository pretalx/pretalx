# V2-189 · `UserEventPreferences.clear` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/preferences.py` (dòng 111–123)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_189_UserEventPreferences_clear.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-189-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L119→L120 (Đúng); L122→L123 (Đúng) |
| P2 | V2-189-WB-02 | `START → 1 → 3 → EXIT` | L119→L122 (Sai); L122→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-189-WB-01 | P1 | `test_V2_189_C2_01_dict_parent_and_commit_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_189_UserEventPreferences_clear.py` | L119→L120 (Đúng); L122→L123 (Đúng) | Pass |
| V2-189-WB-02 | P2 | `test_V2_189_C2_02_non_dict_parent_and_commit_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_189_UserEventPreferences_clear.py` | L119→L122 (Sai); L122→thoát hàm (Sai) | Pass |
