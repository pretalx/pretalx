# V2-222 · `SubmissionTypeViewSet.perform_destroy` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/submission.py` (dòng 569–579)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_222_SubmissionTypeViewSet_perform_destroy.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-222-WB-01 | `START → 1 → 3 → EXIT` | L570→L574 (Sai) |
| P2 | V2-222-WB-02 | `START → 1 → 2 → EXIT` | L570→L571 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-222-WB-01 | P1 | `test_v2_222_c2_branch_l570_false_super_succeeds` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_222_SubmissionTypeViewSet_perform_destroy.py` | L570→L574 (Sai) | Pass |
| V2-222-WB-02 | P2 | `test_v2_222_c2_branch_l570_true_cannot_delete` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_222_SubmissionTypeViewSet_perform_destroy.py` | L570→L571 (Đúng) | Pass |
