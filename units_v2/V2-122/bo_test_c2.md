# V2-122 · `adopt_profile_picture` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 149–158)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_122_adopt_profile_picture.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-122-WB-01 | `START → 1 → 3 → 5 → EXIT` | L151→L153 (Sai); L153→L156 (Sai); L156→thoát hàm (Sai) |
| P2 | V2-122-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L151→L153 (Sai); L153→L154 (Đúng); L156→L157 (Đúng) |
| P3 | V2-122-WB-03 | `START → 1 → 2 → EXIT` | L151→L152 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-122-WB-01 | P1 | `test_c2_picture_owned_and_user_already_has_picture` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_122_adopt_profile_picture.py` | L151→L153 (Sai); L153→L156 (Sai); L156→thoát hàm (Sai) | Pass |
| V2-122-WB-02 | P2 | `test_c2_picture_unowned_and_user_without_picture` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_122_adopt_profile_picture.py` | L151→L153 (Sai); L153→L154 (Đúng); L156→L157 (Đúng) | Pass |
| V2-122-WB-03 | P3 | `test_c2_no_picture_early_return` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_122_adopt_profile_picture.py` | L151→L152 (Đúng) | Pass |
