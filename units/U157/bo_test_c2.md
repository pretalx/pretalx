# U157 · `task_cleanup_file` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tasks.py` (dòng 55–88)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U157_task_cleanup_file.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U157-WB-01 | `START → 2 → 4 → 5 → 7 → 8 → EXIT` | L71→L74 (Sai); L78→L79 (Đúng); L80→L83 (Sai); L84→L85 (Đúng) |
| P2 | U157-WB-02 | `START → 2 → 4 → 7 → 8 → 7 → EXIT` | L71→L74 (Sai); L78→L83 (Sai); L84→L85 (Đúng); L84→thoát hàm (Sai) |
| P3 | U157-WB-03 | `START → 2 → 4 → 5 → 6 → EXIT` | L71→L74 (Sai); L78→L79 (Đúng); L80→L81 (Đúng) |
| P4 | U157-WB-04 | `START → 2 → 3 → EXIT` | L71→L72 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U157-WB-01 | P1 | has_instance=True | assert deleted == [str(target)] | L71→L74 (Sai); L78→L79 (Đúng); L80→L83 (Sai); L84→L85 (Đúng) | Pass |
| U157-WB-02 | P2 | Kịch bản dựng trong test: skips missing and logs delete error | assert deleted == []; assert f"Deleting file {existing} failed." in caplog.text | L71→L74 (Sai); L78→L83 (Sai); L84→L85 (Đúng); L84→thoát hàm (Sai) | Pass |
| U157-WB-03 | P3 | Kịch bản dựng trong test: keeps file still referenced | assert deleted == []; assert target.exists() | L71→L74 (Sai); L78→L79 (Đúng); L80→L81 (Đúng) | Pass |
| U157-WB-04 | P4 | Kịch bản dựng trong test: returns for unknown model | Không ném ngoại lệ (test không có assert: chạy hết là đạt) | L71→L72 (Đúng) | Pass |
