# V2-060 · `FormSignalMixin.extra_forms` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 76–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_060_FormSignalMixin_extra_forms.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B4', 'label': ''}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B11', 'label': 'thoát vòng lặp'}, {'from': 'B4', 'to': 'B5', 'label': 'lặp'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B4', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B4', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B4', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-060-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 11 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 4 → 9 → 10 → EXIT` | L77→L79 (Sai); L83→L86 (lặp); L83→L92 (thoát vòng lặp); L86→L87 (Đúng); L86→L88 (Sai); L88→L89 (Đúng); L88→L90 (Sai); L90→L83 (Sai); L90→L91 (Đúng) |
| P2 | V2-060-WB-02 | `START → 1 → 2 → EXIT` | L77→L78 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-060-WB-01 | P1 | `test_c2_all_response_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_060_FormSignalMixin_extra_forms.py` | L77→L79 (Sai); L83→L86 (lặp); L83→L92 (thoát vòng lặp); L86→L87 (Đúng); L86→L88 (Sai); L88→L89 (Đúng); L88→L90 (Sai); L90→L83 (Sai); L90→L91 (Đúng) | Pass |
| V2-060-WB-02 | P2 | `test_c2_no_signal_early_return` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_060_FormSignalMixin_extra_forms.py` | L77→L78 (Đúng) | Pass |
