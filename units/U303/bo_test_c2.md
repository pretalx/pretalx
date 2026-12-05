# U303 · `TalkSlot.signup_status` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 201–206)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U303_TalkSlot_signup_status.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U303-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → EXIT` | L202→L203 (Đúng); L202→L204 (Sai); L204→L205 (Đúng); L204→L206 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U303-WB-01 | P1 | Kịch bản dựng trong test: talk slot signup status branches | assert TalkSlot.signup_status.func(annotated) == "waiting"; assert TalkSlot.signup_status.func(no_sub) is None; assert TalkSlot.signup_status.func(with_sub) == "available" | L202→L203 (Đúng); L202→L204 (Sai); L204→L205 (Đúng); L204→L206 (Sai) | Pass |
