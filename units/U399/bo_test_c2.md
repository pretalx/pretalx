# U399 · `can_be_removed` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/rules.py` (dòng 85–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U399_can_be_removed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U399-WB-01 | `START → 1 → 3 → 4 → EXIT` | L86→L88 (Sai); L88→L89 (Đúng) |
| P2 | U399-WB-02 | `START → 1 → 2 → EXIT` | L86→L87 (Đúng) |
| P3 | U399-WB-03 | `START → 1 → 3 → 5 → EXIT` | L86→L88 (Sai); L88→L90 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U399-WB-01 | P1 | obj=namespace(state=SubmissionStates.SUBMITTED) | expected=True ¦ assert can_be_removed(None, obj) is expected | L86→L88 (Sai); L88→L89 (Đúng) | Pass |
| U399-WB-02 | P2 | obj=None | expected=None ¦ assert can_be_removed(None, obj) is expected | L86→L87 (Đúng) | Pass |
| U399-WB-03 | P3 | obj=namespace(state=SubmissionStates.DRAFT) | expected=False ¦ assert can_be_removed(None, obj) is expected | L86→L88 (Sai); L88→L90 (Sai) | Pass |
