# V2-083 · `AddSpeakerForm.clean_speaker` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 167–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_083_AddSpeakerForm_clean_speaker.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B9', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-083-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 9 → EXIT` | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L184 (Sai) |
| P2 | V2-083-WB-02 | `START → 1 → 2 → EXIT` | L169→L170 (Đúng) |
| P3 | V2-083-WB-03 | `START → 1 → 3 → 10 → EXIT` | L169→L171 (Sai); L171→L185 (Sai) |
| P4 | V2-083-WB-04 | `START → 1 → 3 → 4 → 6 → 7 → 8 → EXIT` | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L181 (Đúng) |
| P5 | V2-083-WB-05 | `START → 1 → 3 → 4 → 5 → EXIT` | L169→L171 (Sai); L171→L172 (Đúng); L172→L173 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-083-WB-01 | P1 | `test_V2_083_C2_branch_profile_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_083_AddSpeakerForm_clean_speaker.py` | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L184 (Sai) | Pass |
| V2-083-WB-02 | P2 | `test_V2_083_C2_branch_empty_value_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_083_AddSpeakerForm_clean_speaker.py` | L169→L170 (Đúng) | Pass |
| V2-083-WB-03 | P3 | `test_V2_083_C2_branch_not_profile_email` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_083_AddSpeakerForm_clean_speaker.py` | L169→L171 (Sai); L171→L185 (Sai) | Pass |
| V2-083-WB-04 | P4 | `test_V2_083_C2_branch_profile_not_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_083_AddSpeakerForm_clean_speaker.py` | L169→L171 (Sai); L171→L172 (Đúng); L172→L174 (Sai); L180→L181 (Đúng) | Pass |
| V2-083-WB-05 | P5 | `test_V2_083_C2_branch_profile_standalone_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_083_AddSpeakerForm_clean_speaker.py` | L169→L171 (Sai); L171→L172 (Đúng); L172→L173 (Đúng) | Pass |
