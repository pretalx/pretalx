# V2-072 · `parse_attributes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/components.py` (dòng 91–113)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_072_parse_attributes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-072-WB-01 | `START → 1 → 10 → 1 → 2 → 3 → 5 → 7 → 9 → EXIT` | L95→L113 (thoát vòng lặp); L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L112 (Sai) |
| P2 | V2-072-WB-02 | `START → 1 → 2 → 3 → 5 → 7 → 8 → 7 → 9 → EXIT` | L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai) |
| P3 | V2-072-WB-03 | `START → 1 → 2 → 3 → 4 → EXIT` | L95→L96 (lặp); L97→L98 (Đúng) |
| P4 | V2-072-WB-04 | `START → 1 → 2 → 3 → 5 → 6 → EXIT` | L95→L96 (lặp); L97→L101 (Sai); L101→L102 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-072-WB-01 | P1 | `test_parse_attributes_empty_and_valid_pairs` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_072_parse_attributes.py` | L95→L113 (thoát vòng lặp); L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L112 (Sai) | Pass |
| V2-072-WB-02 | P2 | `test_parse_attributes_rejects_duplicate_attribute` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_072_parse_attributes.py` | L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai) | Pass |
| V2-072-WB-03 | P3 | `test_parse_attributes_rejects_malformed_pair[card title=]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_072_parse_attributes.py` | L95→L96 (lặp); L97→L98 (Đúng) | Pass |
| V2-072-WB-04 | P4 | `test_parse_attributes_rejects_unknown_attribute_with_and_without_slots` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_072_parse_attributes.py` | L95→L96 (lặp); L97→L101 (Sai); L101→L102 (Đúng) | Pass |
