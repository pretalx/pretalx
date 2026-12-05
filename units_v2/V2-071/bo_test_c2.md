# V2-071 · `SubmissionOrgaSerializer.create` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 396–415)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_071_SubmissionOrgaSerializer_create.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-071-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → 10 → EXIT` | L400→L402 (Sai); L402→L405 (Sai); L411→L413 (Sai); L413→L415 (Sai) |
| P2 | V2-071-WB-02 | `START → 1 → 2 → 3 → 4 → 6 → 7 → 8 → 9 → EXIT` | L400→L401 (Đúng); L402→L403 (Đúng); L411→L412 (Đúng); L413→L414 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-071-WB-01 | P1 | `test_c2_all_false_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_071_SubmissionOrgaSerializer_create.py` | L400→L402 (Sai); L402→L405 (Sai); L411→L413 (Sai); L413→L415 (Sai) | Pass |
| V2-071-WB-02 | P2 | `test_c2_all_true_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_071_SubmissionOrgaSerializer_create.py` | L400→L401 (Đúng); L402→L403 (Đúng); L411→L412 (Đúng); L413→L414 (Đúng) | Pass |
