# V2-051 · `validate_image` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/image.py` (dòng 42–73)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_051_validate_image.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B13', 'label': 'Đúng'}, {'from': 'B10', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B12', 'to': 'EXIT', 'label': ''}, {'from': 'B13', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B9', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'B8', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-051-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 10 → 11 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L50 (Đúng); L72→L73 (Đúng) |
| P2 | V2-051-WB-02 | `START → 1 → 3 → 5 → 9 → 10 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai); L72→thoát hàm (Sai) |
| P3 | V2-051-WB-03 | `START → 1 → 2 → EXIT` | L43→L44 (Đúng) |
| P4 | V2-051-WB-04 | `START → 1 → 3 → 5 → 6 → 8 → 10 → EXIT` | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L51 (Sai); L72→thoát hàm (Sai) |
| P5 | V2-051-WB-05 | `START → 1 → 3 → 4 → 10 → 11 → EXIT` | L43→L46 (Sai); L46→L47 (Đúng); L72→L73 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-051-WB-01 | P1 | `test_c2_read_with_seek` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_051_validate_image.py` | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L50 (Đúng); L72→L73 (Đúng) | Pass |
| V2-051-WB-02 | P2 | `test_c2_dict_content_no_seek` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_051_validate_image.py` | L43→L46 (Sai); L46→L48 (Sai); L48→L53 (Sai); L72→thoát hàm (Sai) | Pass |
| V2-051-WB-03 | P3 | `test_c2_f_is_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_051_validate_image.py` | L43→L44 (Đúng) | Pass |
| V2-051-WB-04 | P4 | `test_c2_read_without_callable_seek` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_051_validate_image.py` | L43→L46 (Sai); L46→L48 (Sai); L48→L49 (Đúng); L49→L51 (Sai); L72→thoát hàm (Sai) | Pass |
| V2-051-WB-05 | P5 | `test_c2_temporary_file_path_with_seek` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_051_validate_image.py` | L43→L46 (Sai); L46→L47 (Đúng); L72→L73 (Đúng) | Pass |
