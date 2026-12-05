# V2-316 · `SpeakerTable.get_visible_submissions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 323–335)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_316_SpeakerTable_get_visible_submissions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-316-WB-01 | `START → 1 → 3 → EXIT` | L324→L335 (Sai) |
| P2 | V2-316-WB-02 | `START → 1 → 2 → EXIT` | L324→L325 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-316-WB-01 | P1 | `test_v2_316_c2_branch_false_returns_cached_attr` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_316_SpeakerTable_get_visible_submissions.py` | L324→L335 (Sai) | Pass |
| V2-316-WB-02 | P2 | `test_v2_316_c2_branch_true_prefetches_when_missing_attr` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_316_SpeakerTable_get_visible_submissions.py` | L324→L325 (Đúng) | Pass |
