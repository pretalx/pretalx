# V2-124 · `SpeakerProfile.compute_guid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/profile.py` (dòng 191–205)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_124_SpeakerProfile_compute_guid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-124-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L194→L197 (Sai); L197→L198 (Đúng); L200→L202 (Đúng) |
| P2 | V2-124-WB-02 | `START → 1 → 2 → 3 → 5 → 7 → EXIT` | L194→L195 (Đúng); L197→L200 (Sai); L200→L203 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-124-WB-01 | P1 | `test_c2_no_user_id_and_no_code` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_124_SpeakerProfile_compute_guid.py` | L194→L197 (Sai); L197→L198 (Đúng); L200→L202 (Đúng) | Pass |
| V2-124-WB-02 | P2 | `test_c2_user_id_with_user_code` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_124_SpeakerProfile_compute_guid.py` | L194→L195 (Đúng); L197→L200 (Sai); L200→L203 (Sai) | Pass |
