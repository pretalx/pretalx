# V2-185 · `SpeakerProfileForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 159–173)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_185_SpeakerProfileForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-185-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L162→L163 (Đúng); L166→L167 (Đúng) |
| P2 | V2-185-WB-02 | `START → 1 → 3 → 5 → EXIT` | L162→L166 (Sai); L166→L170 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-185-WB-01 | P1 | `test_V2_185_C2_01_both_fields_present_true_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_185_SpeakerProfileForm_save.py` | L162→L163 (Đúng); L166→L167 (Đúng) | Pass |
| V2-185-WB-02 | P2 | `test_V2_185_C2_02_neither_field_present_false_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_185_SpeakerProfileForm_save.py` | L162→L166 (Sai); L166→L170 (Sai) | Pass |
