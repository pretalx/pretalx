# V2-352 · `SubmissionSpeakers.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 475–478)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_352_SubmissionSpeakers_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-352-WB-01 | `START → 1 → 2 → EXIT` | L476→L477 (Đúng) |
| P2 | V2-352-WB-02 | `START → 1 → 3 → EXIT` | L476→L478 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-352-WB-01 | P1 | `test_c2_branch_L476_to_L477_no_perm_raises_http404` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_352_SubmissionSpeakers_post.py` | L476→L477 (Đúng) | Pass |
| V2-352-WB-02 | P2 | `test_c2_branch_L476_to_L478_has_perm_calls_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_352_SubmissionSpeakers_post.py` | L476→L478 (Sai) | Pass |
