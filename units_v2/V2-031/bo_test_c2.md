# V2-031 · `JSONSerializer.format_value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 169–182)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_031_JSONSerializer_format_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B11', 'to': 'B12', 'label': 'Đúng'}, {'from': 'B11', 'to': 'B13', 'label': 'Sai'}, {'from': 'B12', 'to': 'EXIT', 'label': ''}, {'from': 'B13', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B11', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-031-WB-01 | `START → 1 → 3 → 4 → 3 → 5 → 7 → 9 → 11 → 12 → EXIT` | L170→L172 (Sai); L172→L173 (Đúng); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L181 (Đúng) |
| P2 | V2-031-WB-02 | `START → 1 → 2 → EXIT` | L170→L171 (Đúng) |
| P3 | V2-031-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L175 (Đúng) |
| P4 | V2-031-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L177 (Đúng) |
| P5 | V2-031-WB-05 | `START → 1 → 3 → 5 → 7 → 9 → 10 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L179 (Đúng) |
| P6 | V2-031-WB-06 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → EXIT` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L182 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-031-WB-01 | P1 | `test_c2_L172_true_collection` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_031_JSONSerializer_format_value.py` | L170→L172 (Sai); L172→L173 (Đúng); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L181 (Đúng) | Pass |
| V2-031-WB-02 | P2 | `test_c2_L170_true_locale_true_and_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_031_JSONSerializer_format_value.py` | L170→L171 (Đúng) | Pass |
| V2-031-WB-03 | P3 | `test_c2_L174_true_datetime` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_031_JSONSerializer_format_value.py` | L170→L172 (Sai); L172→L174 (Sai); L174→L175 (Đúng) | Pass |
| V2-031-WB-04 | P4 | `test_c2_L176_true_date_and_time` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_031_JSONSerializer_format_value.py` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L177 (Đúng) | Pass |
| V2-031-WB-05 | P5 | `test_c2_L178_true_decimal` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_031_JSONSerializer_format_value.py` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L179 (Đúng) | Pass |
| V2-031-WB-06 | P6 | `test_c2_L180_false_other_object` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_031_JSONSerializer_format_value.py` | L170→L172 (Sai); L172→L174 (Sai); L174→L176 (Sai); L176→L178 (Sai); L178→L180 (Sai); L180→L182 (Sai) | Pass |
