# V2-079 · `validate_key` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/css.py` (dòng 112–130)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_079_validate_key.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 12`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-079-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → EXIT → 5 → 4 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) |
| P2 | V2-079-WB-02 | `START → 1 → 2 → EXIT` | L113→L114 (Đúng) |
| P3 | V2-079-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L117→L120 (Đúng) |
| P4 | V2-079-WB-04 | `START → 1 → 3 → 7 → EXIT` | L113→L115 (Sai); L115→L126 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-079-WB-01 | P1 | `test_validate_key_allows_valid_prefixed_property_values[border-top-1px solid black]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_079_validate_key.py` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) | Pass |
| V2-079-WB-02 | P2 | `test_validate_key_allows_acceptable_css_property` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_079_validate_key.py` | L113→L114 (Đúng) | Pass |
| V2-079-WB-03 | P3 | `test_validate_key_rejects_disallowed_attribute_in_prefixed_property` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_079_validate_key.py` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L117→L120 (Đúng) | Pass |
| V2-079-WB-04 | P4 | `test_validate_key_rejects_disallowed_css_property` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_079_validate_key.py` | L113→L115 (Sai); L115→L126 (Sai) | Pass |
