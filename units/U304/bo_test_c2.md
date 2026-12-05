# U304 · `redeem_access_code` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/access_code.py` (dòng 24–36)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U304_redeem_access_code.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U304-WB-01 | `START → 1 → 3 → EXIT` | L31→L33 (Sai) |
| P2 | U304-WB-02 | `START → 1 → 2 → EXIT` | L31→L32 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U304-WB-01 | P1 | Kịch bản dựng trong test: increments and refreshes when valid | assert calls["filter_kwargs"] == {"pk": 7}; assert "redeemed" in calls["update_kwargs"]; assert refreshed == [{"fields": ["redeemed"]}] | L31→L33 (Sai) | Pass |
| U304-WB-02 | P2 | Kịch bản dựng trong test: raises when locked missing | ném SubmissionError | L31→L32 (Đúng) | Pass |
