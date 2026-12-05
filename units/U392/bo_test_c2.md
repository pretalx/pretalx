# U392 · `propagate_default_duration` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission_type.py` (dòng 9–13)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U392_propagate_default_duration.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U392-WB-01 | `START → 1 → 2 → 1 → EXIT` | L10→L13 (lặp); L10→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U392-WB-01 | P1 | Kịch bản dựng trong test: updates matching submissions | assert query.selected_related == ("event", "submission_type"); assert query.filter_kwargs == {"duration__isnull": True}; assert updated == [sub1, sub2] | L10→L13 (lặp); L10→thoát hàm (thoát vòng lặp) | Pass |
