# U390 · `talks_for_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 178–185)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U390_talks_for_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U390-WB-01 | `START → 1 → 2 → EXIT` | L183→L184 (Đúng) |
| P2 | U390-WB-02 | `START → 1 → 3 → EXIT` | L183→L185 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U390-WB-01 | P1 | Kịch bản dựng trong test: with schedule | assert submission_queries.talks_for_event(event) == "sorted-talks" | L183→L184 (Đúng) | Pass |
| U390-WB-02 | P2 | Kịch bản dựng trong test: without schedule | assert submission_queries.talks_for_event(event) == "empty" | L183→L185 (Sai) | Pass |
