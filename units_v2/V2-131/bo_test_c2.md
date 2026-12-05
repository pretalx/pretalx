# V2-131 · `V1SubmitterAccessCodeSerializer.to_representation` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/access_code.py` (dòng 97–120)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B4', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'B7', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-131-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L108→L111 (Sai); L113→L118 (Sai) |
| P2 | V2-131-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L108→L109 (Đúng); L113→L114 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-131-WB-01 | P1 | `test_V2_131_C2_both_false_with_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py` | L108→L111 (Sai); L113→L118 (Sai) | Pass |
| V2-131-WB-02 | P2 | `test_V2_131_C2_both_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_131_V1SubmitterAccessCodeSerializer_to_representation.py` | L108→L109 (Đúng); L113→L114 (Đúng) | Pass |
