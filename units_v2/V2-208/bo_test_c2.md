# V2-208 · `is_public_and_versioned` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/widget.py` (dòng 55–62)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_208_is_public_and_versioned.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-208-WB-01 | `START → 1 → 3 → EXIT` | L57→L62 (Sai) |
| P2 | V2-208-WB-02 | `START → 1 → 2 → EXIT` | L57→L59 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-208-WB-01 | P1 | `test_is_public_and_versioned_non_wip_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_208_is_public_and_versioned.py` | L57→L62 (Sai) | Pass |
| V2-208-WB-02 | P2 | `test_is_public_and_versioned_wip_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_208_is_public_and_versioned.py` | L57→L59 (Đúng) | Pass |
