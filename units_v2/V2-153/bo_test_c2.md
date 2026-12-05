# V2-153 · `CachedFile.build_absolute_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/file.py` (dòng 59–69)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_153_CachedFile_build_absolute_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B6', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-153-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L61→L63 (Sai); L67→L69 (Sai) |
| P2 | V2-153-WB-02 | `START → 1 → 2 → EXIT` | L61→L62 (Đúng) |
| P3 | V2-153-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L61→L63 (Sai); L67→L68 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-153-WB-01 | P1 | `test_c2_l67_false_returns_absolute_uri` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_153_CachedFile_build_absolute_url.py` | L61→L63 (Sai); L67→L69 (Sai) | Pass |
| V2-153-WB-02 | P2 | `test_c2_l61_true_falsy_file_field` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_153_CachedFile_build_absolute_url.py` | L61→L62 (Đúng) | Pass |
| V2-153-WB-03 | P3 | `test_c2_l67_true_request_is_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_153_CachedFile_build_absolute_url.py` | L61→L63 (Sai); L67→L68 (Đúng) | Pass |
