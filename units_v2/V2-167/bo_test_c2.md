# V2-167 · `apply_timezone_edit` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/event.py` (dòng 408–421)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_167_apply_timezone_edit.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-167-WB-01 | `START → 1 → 3 → 4 → 5 → EXIT` | L413→L416 (Sai); L420→L421 (Đúng) |
| P2 | V2-167-WB-02 | `START → 1 → 3 → 4 → EXIT` | L413→L416 (Sai); L420→thoát hàm (Sai) |
| P3 | V2-167-WB-03 | `START → 1 → 2 → EXIT` | L413→L414 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-167-WB-01 | P1 | `test_c2_branch_delta_nonzero` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_167_apply_timezone_edit.py` | L413→L416 (Sai); L420→L421 (Đúng) | Pass |
| V2-167-WB-02 | P2 | `test_c2_branch_delta_zero` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_167_apply_timezone_edit.py` | L413→L416 (Sai); L420→thoát hàm (Sai) | Pass |
| V2-167-WB-03 | P3 | `test_c2_branch_no_first_slot` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_167_apply_timezone_edit.py` | L413→L414 (Đúng) | Pass |
