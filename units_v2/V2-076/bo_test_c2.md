# V2-076 · `should_block_access` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/ssrf.py` (dòng 30–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_076_should_block_access.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-076-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 7 → 9 → EXIT` | L37→L39 (Sai); L39→L41 (Sai); L41→L43 (Sai); L43→L44 (Đúng); L43→L46 (Sai) |
| P2 | V2-076-WB-02 | `START → 1 → 3 → 4 → EXIT` | L37→L39 (Sai); L39→L40 (Đúng) |
| P3 | V2-076-WB-03 | `START → 1 → 2 → EXIT` | L37→L38 (Đúng) |
| P4 | V2-076-WB-04 | `START → 1 → 3 → 5 → 6 → EXIT` | L37→L39 (Sai); L39→L41 (Sai); L41→L42 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-076-WB-01 | P1 | `test_V2_076_C2_branch_public_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_076_should_block_access.py` | L37→L39 (Sai); L39→L41 (Sai); L41→L43 (Sai); L43→L44 (Đúng); L43→L46 (Sai) | Pass |
| V2-076-WB-02 | P2 | `test_V2_076_C2_branch_loopback_and_link_local_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_076_should_block_access.py` | L37→L39 (Sai); L39→L40 (Đúng) | Pass |
| V2-076-WB-03 | P3 | `test_V2_076_C2_branch_multicast_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_076_should_block_access.py` | L37→L38 (Đúng) | Pass |
| V2-076-WB-04 | P4 | `test_V2_076_C2_branch_private_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_076_should_block_access.py` | L37→L39 (Sai); L39→L41 (Sai); L41→L42 (Đúng) | Pass |
