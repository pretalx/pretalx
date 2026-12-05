# U286 · `SubmissionValuesMixin._anonymisable` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 131–134)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U286_SubmissionValuesMixin__anonymisable.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U286-WB-01 | `START → 1 → 3 → EXIT` | L132→L134 (Sai) |
| P2 | U286-WB-02 | `START → 1 → 2 → EXIT` | L132→L133 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U286-WB-01 | P1 | can_view_speakers=False; is_anonymised=False | expected='raw-title' ¦ assert table._anonymisable(record, "title") == expected | L132→L134 (Sai) | Pass |
| U286-WB-02 | P2 | can_view_speakers=False; is_anonymised=True | expected='anon-title' ¦ assert table._anonymisable(record, "title") == expected | L132→L133 (Đúng) | Pass |
