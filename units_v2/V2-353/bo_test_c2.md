# V2-353 · `SubmissionContent.object` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 543–551)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_353_SubmissionContent_object.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-353-WB-01 | `START → 1 → 2 → EXIT` | L549→L550 (Đúng) |
| P2 | V2-353-WB-02 | `START → 1 → 3 → EXIT` | L549→L551 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-353-WB-01 | P1 | `test_c2_branch_L549_to_L550_http404_new_path_returns_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_353_SubmissionContent_object.py` | L549→L550 (Đúng) | Pass |
| V2-353-WB-02 | P2 | `test_c2_branch_L549_to_L551_http404_other_path_returns_not_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_353_SubmissionContent_object.py` | L549→L551 (Sai) | Pass |
