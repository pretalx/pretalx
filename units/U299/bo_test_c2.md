# U299 · `UserForm._increment_rate_limit` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 348–353)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U299_UserForm__increment_rate_limit.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U299-WB-01 | `START → 1 → 2 → EXIT` | L349→L350 (Đúng) |
| P2 | U299-WB-02 | `START → 1 → EXIT` | L349→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U299-WB-01 | P1 | Kịch bản dựng trong test: user form increment rate limit increments existing key | assert calls == [("incr", "rl:127.0.0.1")] | L349→L350 (Đúng) | Pass |
| U299-WB-02 | P2 | Kịch bản dựng trong test: user form increment rate limit without key | assert calls == [] | L349→thoát hàm (Sai) | Pass |
