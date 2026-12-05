# V2-107 · `copy_table_exports` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/receivers.py` (dòng 111–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_107_copy_table_exports.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = [{'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'lặp'}, {'from': 'B7', 'to': 'EXIT', 'label': 'thoát vòng lặp'}, {'from': 'B8', 'to': 'B7', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-107-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 7 → EXIT` | L125→L127 (Sai); L128→L130 (Sai); L131→L132 (lặp); L131→thoát hàm (thoát vòng lặp) |
| P2 | V2-107-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L125→L127 (Sai); L128→L129 (Đúng) |
| P3 | V2-107-WB-03 | `START → 1 → 2 → EXIT` | L125→L126 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-107-WB-01 | P1 | `test_c2_copies_multiple_exports_full_loop` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_107_copy_table_exports.py` | L125→L127 (Sai); L128→L130 (Sai); L131→L132 (lặp); L131→thoát hàm (thoát vòng lặp) | Pass |
| V2-107-WB-02 | P2 | `test_c2_source_found_but_no_exports` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_107_copy_table_exports.py` | L125→L127 (Sai); L128→L129 (Đúng) | Pass |
| V2-107-WB-03 | P3 | `test_c2_source_not_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_107_copy_table_exports.py` | L125→L126 (Đúng) | Pass |
