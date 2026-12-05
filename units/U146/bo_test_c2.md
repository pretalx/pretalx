# U146 · `reorder_speakers` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 526–550)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U146_reorder_speakers.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U146-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → 6 → 7 → 6 → 8 → EXIT` | L531→L532 (lặp); L531→L535 (thoát vòng lặp); L532→L533 (Đúng); L532→L534 (Sai); L542→L543 (Đúng); L542→L544 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U146-WB-01 | P1 | Kịch bản dựng trong test: branches | assert logs == []; assert len(bulk_updates) == 1; assert role2.position == 0; … (+4 assert) | L531→L532 (lặp); L531→L535 (thoát vòng lặp); L532→L533 (Đúng); L532→L534 (Sai); L542→L543 (Đúng); L542→L544 (Sai) | Pass |
