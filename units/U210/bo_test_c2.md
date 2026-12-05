# U210 · `task_process_image` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tasks.py` (dòng 18–30)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U210_task_process_image.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U210-WB-01 | `START → 2 → 4 → EXIT` | L24→L26 (Sai) |
| P2 | U210-WB-02 | `START → 2 → 3 → EXIT` | L24→L25 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U210-WB-01 | P1 | exc_type=<class 'OSError'> | assert "Could not process image /tmp/avatar.png" in caplog.text | L24→L26 (Sai) | Pass |
| U210-WB-02 | P2 | Kịch bản dựng trong test: returns when image missing or name mismatch | assert called == [] | L24→L25 (Đúng) | Pass |
