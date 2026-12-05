# U056 · `calculate_schedule_changes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 166–243)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U056_calculate_schedule_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 34`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U056-WB-01 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 11 → 10 → 17 → 11 → 12 → 11 → 13 → 14 → 13 → 15 → 17 → 18 → 17 → 24 → 18 → 19 → 18 → 20 → 21 → 20 → 22 → EXIT` | L175→L179 (Sai); L201→L202 (lặp); L201→L203 (thoát vòng lặp); L203→L204 (lặp); L203→L206 (thoát vòng lặp); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L210→L211 (Đúng); L210→L212 (Sai); L212→L213 (Đúng); L212→L215 (Sai); L223→L224 (lặp); L223→L237 (thoát vòng lặp); L224→L225 (Đúng); L224→L226 (Sai); L226→L227 (Đúng); L226→L229 (Sai) |
| P2 | U056-WB-02 | `START → 1 → 2 → EXIT` | L175→L176 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U056-WB-01 | P1 | Kịch bản dựng trong test: covers new canceled moved and duplicates | assert result["action"] == "update"; assert set(result["canceled_talks"]) == {old_can_1, old_can_2}; assert set(result["new_talks"]) == {new_new_1, new_new_2, new_gain_extra}; … (+5 assert) | L175→L179 (Sai); L201→L202 (lặp); L201→L203 (thoát vòng lặp); L203→L204 (lặp); L203→L206 (thoát vòng lặp); L209→L210 (lặp); L209→L223 (thoát vòng lặp); L210→L211 (Đúng); L210→L212 (Sai); L212→L213 (Đúng); L212→L215 (Sai); L223→L224 (lặp); L223→L237 (thoát vòng lặp); L224→L225 (Đúng); L224→L226 (Sai); L226→L227 (Đúng); L226→L229 (Sai) | Pass |
| U056-WB-02 | P2 | Kịch bản dựng trong test: first schedule | assert changes.calculate_schedule_changes(schedule) == { "count": 0, "action": "create", "new_talks": [], "canceled_talks": [], "moved_talks": [], } | L175→L176 (Đúng) | Pass |
