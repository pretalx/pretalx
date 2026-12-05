# U081 · `_serialize_changes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 16–60)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U081_serialize_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U081-WB-01 | `START → 2 → 3 → 2 → 4 → 5 → 4 → 6 → 7 → 6 → 8 → EXIT` | L25→L26 (lặp); L25→L33 (thoát vòng lặp); L33→L34 (lặp); L33→L41 (thoát vòng lặp); L41→L42 (lặp); L41→L60 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U081-WB-01 | P1 | Kịch bản dựng trong test: handles all populated and none fields | assert result == { "count": 6, "action": "update", "new_talks": [ {"id": 1, "submission_code": "S1"}, {"id": 2, "submission_code": None}, ], "canceled_talks": [ {"id": 3, "submission_code": "S2"}, {"id": 4, "submission_code": None}, ], "moved_talks": [ { "submission_code": "S3", "old_start": "2025-… | L25→L26 (lặp); L25→L33 (thoát vòng lặp); L33→L34 (lặp); L33→L41 (thoát vòng lặp); L41→L42 (lặp); L41→L60 (thoát vòng lặp) | Pass |
