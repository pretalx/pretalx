# V2-155 · `read_config_files` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/settings/config.py` (dòng 100–121)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_155_read_config_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B6', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B6', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-155-WB-01 | `START → 1 → 3 → 5 → EXIT` | L101→L105 (Sai); L105→L110 (Sai) |
| P2 | V2-155-WB-02 | `START → 1 → 2 → EXIT` | L101→L102 (Đúng) |
| P3 | V2-155-WB-03 | `START → 1 → 3 → 4 → EXIT` | L101→L105 (Sai); L105→L108 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-155-WB-01 | P1 | `test_c2_l105_false_no_default_files_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_155_read_config_files.py` | L101→L105 (Sai); L105→L110 (Sai) | Pass |
| V2-155-WB-02 | P2 | `test_c2_l101_true_reads_env_config_file` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_155_read_config_files.py` | L101→L102 (Đúng) | Pass |
| V2-155-WB-03 | P3 | `test_c2_l105_true_skips_default_config_files` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_155_read_config_files.py` | L101→L105 (Sai); L105→L108 (Đúng) | Pass |
