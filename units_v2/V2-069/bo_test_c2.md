# V2-069 · `V1SubmitterAccessCodeSerializer.update` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 132–144)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_069_V1SubmitterAccessCodeSerializer_update.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B5', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B9', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-069-WB-01 | `START → 1 → 3 → 4 → 5 → 7 → 8 → EXIT` | L136→L138 (Sai); L138→L139 (Đúng); L140→L142 (Sai); L142→L143 (Đúng) |
| P2 | V2-069-WB-02 | `START → 1 → 2 → 5 → 6 → EXIT` | L136→L137 (Đúng); L140→L141 (Đúng) |
| P3 | V2-069-WB-03 | `START → 1 → 3 → 5 → 7 → 9 → EXIT` | L136→L138 (Sai); L138→L140 (Sai); L140→L142 (Sai); L142→L144 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-069-WB-01 | P1 | `test_c2_clear_track_and_clear_submission_type` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_069_V1SubmitterAccessCodeSerializer_update.py` | L136→L138 (Sai); L138→L139 (Đúng); L140→L142 (Sai); L142→L143 (Đúng) | Pass |
| V2-069-WB-02 | P2 | `test_c2_set_track_and_set_submission_type` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_069_V1SubmitterAccessCodeSerializer_update.py` | L136→L137 (Đúng); L140→L141 (Đúng) | Pass |
| V2-069-WB-03 | P3 | `test_c2_skip_both_when_absent_from_initial_data` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_069_V1SubmitterAccessCodeSerializer_update.py` | L136→L138 (Sai); L138→L140 (Sai); L140→L142 (Sai); L142→L144 (Sai) | Pass |
