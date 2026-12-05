# V2-355 · `Anonymise.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 899–911)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_355_Anonymise_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-355-WB-01 | `START → 1 → 2 → EXIT` | L902→L903 (Đúng) |
| P2 | V2-355-WB-02 | `START → 1 → 3 → EXIT` | L902→L911 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-355-WB-01 | P1 | `test_V2_355_c2_with_next_unanonymised` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_355_Anonymise_get_context_data.py` | L902→L903 (Đúng) | Pass |
| V2-355-WB-02 | P2 | `test_V2_355_c2_without_next_unanonymised` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_355_Anonymise_get_context_data.py` | L902→L911 (Sai) | Pass |
