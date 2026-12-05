# U254 · `set_pending_state` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 407–419)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U254_set_pending_state.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U254-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → EXIT` | L408→L409 (Đúng); L408→L412 (Sai); L415→L419 (Đúng); L415→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U254-WB-01 | P1 | Kịch bản dựng trong test: branches | assert sub.pending_state == SubmissionStates.REJECTED; assert slot_calls == []; assert sub.pending_state == SubmissionStates.ACCEPTED; … (+3 assert) | L408→L409 (Đúng); L408→L412 (Sai); L415→L419 (Đúng); L415→thoát hàm (Sai) | Pass |
