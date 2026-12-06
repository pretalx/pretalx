# V2-116 · `collect_signal` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 13–20)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_116_collect_signal.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-116-WB-01 | `START → 1 → 2 → 1 → 6 → 2 → 3 → 2 → 4 → 1 → 4 → 5 → EXIT` | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L17 (Đúng); L16→L18 (Sai); L18→L15 (Sai); L18→L19 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-116-WB-01 | P1 | `test_c2_loop_multiple_iterations_all_paths` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_116_collect_signal.py` | L15→L16 (lặp); L15→L20 (thoát vòng lặp); L16→L17 (Đúng); L16→L18 (Sai); L18→L15 (Sai); L18→L19 (Đúng) | Pass |
