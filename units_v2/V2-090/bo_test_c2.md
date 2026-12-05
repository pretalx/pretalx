# V2-090 · `shred_speaker_profile` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 124–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_090_shred_speaker_profile.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'lặp'}, {'from': 'B6', 'to': 'B8', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B6', 'label': ''}, {'from': 'B8', 'to': 'B10', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-090-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 8 → 9 → 10 → EXIT` | L126→L128 (Sai); L128→L131 (Sai); L138→L139 (lặp); L138→L140 (thoát vòng lặp); L142→L144 (Đúng) |
| P2 | V2-090-WB-02 | `START → 1 → 3 → 4 → EXIT` | L126→L128 (Sai); L128→L129 (Đúng) |
| P3 | V2-090-WB-03 | `START → 1 → 2 → EXIT` | L126→L127 (Đúng) |
| P4 | V2-090-WB-04 | `START → 1 → 3 → 5 → 6 → 8 → 9 → 11 → EXIT` | L126→L128 (Sai); L128→L131 (Sai); L138→L140 (thoát vòng lặp); L142→L145 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-090-WB-01 | P1 | `test_c2_L138_loop_two_L142_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_090_shred_speaker_profile.py` | L126→L128 (Sai); L128→L131 (Sai); L138→L139 (lặp); L138→L140 (thoát vòng lặp); L142→L144 (Đúng) | Pass |
| V2-090-WB-02 | P2 | `test_c2_L126_false_L128_true_has_submissions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_090_shred_speaker_profile.py` | L126→L128 (Sai); L128→L129 (Đúng) | Pass |
| V2-090-WB-03 | P3 | `test_c2_L126_true_not_managed` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_090_shred_speaker_profile.py` | L126→L127 (Đúng) | Pass |
| V2-090-WB-04 | P4 | `test_c2_L128_false_L138_zero_L142_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_090_shred_speaker_profile.py` | L126→L128 (Sai); L128→L131 (Sai); L138→L140 (thoát vòng lặp); L142→L145 (Sai) | Pass |
