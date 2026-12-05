# U194 · `update_review_phase` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 94–112)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U194_update_review_phase.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U194-WB-01 | `START → 1 → 2 → 4 → 5 → 6 → EXIT` | L102→L103 (Đúng); L103→L105 (Sai); L110→L111 (Đúng) |
| P2 | U194-WB-02 | `START → 1 → 5 → EXIT` | L102→L107 (Sai); L110→thoát hàm (Sai) |
| P3 | U194-WB-03 | `START → 1 → 2 → 3 → EXIT` | L102→L103 (Đúng); L103→L104 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U194-WB-01 | P1 | Kịch bản dựng trong test: deactivates expired phase and activates next | assert expired_phase.is_active is False; assert saved == [True]; assert activated == [next_phase]; … (+1 assert) | L102→L103 (Đúng); L103→L105 (Sai); L110→L111 (Đúng) | Pass |
| U194-WB-02 | P2 | Kịch bản dựng trong test: returns none when no active or matching phase | assert result is None | L102→L107 (Sai); L110→thoát hàm (Sai) | Pass |
| U194-WB-03 | P3 | Kịch bản dựng trong test: keeps active phase when within window | assert result is active_phase | L102→L103 (Đúng); L103→L104 (Đúng) | Pass |
