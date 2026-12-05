# U391 · `recalculate_event_scores` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 47–51)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U391_recalculate_event_scores.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U391-WB-01 | `START → 1 → 2 → 1 → EXIT` | L48→L51 (lặp); L48→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U391-WB-01 | P1 | Kịch bản dựng trong test: updates each review | assert query.selected_related == ("submission__event", "submission__track"); assert updated == [r1, r2] | L48→L51 (lặp); L48→thoát hàm (thoát vòng lặp) | Pass |
