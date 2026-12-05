# U057 · `_handle_submission_move` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 246–286)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U057_handle_submission_move.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U057-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → EXIT` | L266→L267 (Đúng); L266→L269 (Sai); L269→L270 (Đúng); L269→L274 (Sai); L274→L275 (lặp); L274→L286 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U057-WB-01 | P1 | Kịch bản dựng trong test: diff positive negative and zero | assert new == []; assert canceled == [old_a]; assert len(moved) == 1; … (+7 assert) | L266→L267 (Đúng); L266→L269 (Sai); L269→L270 (Đúng); L269→L274 (Sai); L274→L275 (lặp); L274→L286 (thoát vòng lặp) | Pass |
