# V2-223 · `TrackViewSet.perform_destroy` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/submission.py` (dòng 601–611)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_223_TrackViewSet_perform_destroy.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-223-WB-01 | `START → 1 → 3 → EXIT` | L602→L606 (Sai) |
| P2 | V2-223-WB-02 | `START → 1 → 2 → EXIT` | L602→L603 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-223-WB-01 | P1 | `test_v2_223_c2_branch_l602_false_super_succeeds` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_223_TrackViewSet_perform_destroy.py` | L602→L606 (Sai) | Pass |
| V2-223-WB-02 | P2 | `test_v2_223_c2_branch_l602_true_cannot_delete` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_223_TrackViewSet_perform_destroy.py` | L602→L603 (Đúng) | Pass |
