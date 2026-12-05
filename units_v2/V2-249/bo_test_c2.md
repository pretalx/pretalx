# V2-249 · `Command.handle` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/sendtestemail.py` (dòng 21–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_249_Command_handle.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'lặp'}, {'from': 'B1', 'to': 'EXIT', 'label': 'thoát vòng lặp'}, {'from': 'B2', 'to': 'B1', 'label': ''}, {'from': 'B3', 'to': 'B1', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-249-WB-01 | `START → 1 → 2 → 1 → EXIT` | L22→L23 (lặp); L22→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-249-WB-01 | P1 | `test_v2_249_c2_loop_success_and_exceptions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_249_Command_handle.py` | L22→L23 (lặp); L22→thoát hàm (thoát vòng lặp) | Pass |
