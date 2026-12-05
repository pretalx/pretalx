# V2-173 · `AddSpeakerForm.add_speaker_to` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 270–281)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_173_AddSpeakerForm_add_speaker_to.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B6', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-173-WB-01 | `START → 1 → 3 → 4 → 5 → EXIT` | L271→L273 (Sai); L275→L276 (Đúng) |
| P2 | V2-173-WB-02 | `START → 1 → 2 → EXIT` | L271→L272 (Đúng) |
| P3 | V2-173-WB-03 | `START → 1 → 3 → 4 → 6 → EXIT` | L271→L273 (Sai); L275→L280 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-173-WB-01 | P1 | `test_c2_branch_speaker_has_user_id` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_173_AddSpeakerForm_add_speaker_to.py` | L271→L273 (Sai); L275→L276 (Đúng) | Pass |
| V2-173-WB-02 | P2 | `test_c2_branch_no_speaker_data` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_173_AddSpeakerForm_add_speaker_to.py` | L271→L272 (Đúng) | Pass |
| V2-173-WB-03 | P3 | `test_c2_branch_speaker_without_user_id` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_173_AddSpeakerForm_add_speaker_to.py` | L271→L273 (Sai); L275→L280 (Sai) | Pass |
