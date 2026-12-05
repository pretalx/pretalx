# V2-184 · `filter_by_accepted_role` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/queries/profile.py` (dòng 155–164)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_184_filter_by_accepted_role.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-184-WB-01 | `START → 1 → 3 → 4 → EXIT` | L160→L162 (Sai); L162→L163 (Đúng) |
| P2 | V2-184-WB-02 | `START → 1 → 2 → EXIT` | L160→L161 (Đúng) |
| P3 | V2-184-WB-03 | `START → 1 → 3 → 5 → EXIT` | L160→L162 (Sai); L162→L164 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-184-WB-01 | P1 | `test_V2_184_C2_02_submitter_true_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_184_filter_by_accepted_role.py` | L160→L162 (Sai); L162→L163 (Đúng) | Pass |
| V2-184-WB-02 | P2 | `test_V2_184_C2_01_speaker_true_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_184_filter_by_accepted_role.py` | L160→L161 (Đúng) | Pass |
| V2-184-WB-03 | P3 | `test_V2_184_C2_03_other_role_false_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_184_filter_by_accepted_role.py` | L160→L162 (Sai); L162→L164 (Sai) | Pass |
