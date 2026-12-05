# U398 · `reviewer_can_create_tags` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/rules.py` (dòng 14–21)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U398_reviewer_can_create_tags.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U398-WB-01 | `START → 1 → 3 → 4 → EXIT` | L17→L19 (Sai); L19→L20 (Đúng) |
| P2 | U398-WB-02 | `START → 1 → 2 → EXIT` | L17→L18 (Đúng) |
| P3 | U398-WB-03 | `START → 1 → 3 → 5 → EXIT` | L17→L19 (Sai); L19→L21 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U398-WB-01 | P1 | phase=namespace(can_tag_submissions='create_tags') | expected=True ¦ assert reviewer_can_create_tags(None, obj) is expected | L17→L19 (Sai); L19→L20 (Đúng) | Pass |
| U398-WB-02 | P2 | phase=None | expected=False ¦ assert reviewer_can_create_tags(None, obj) is expected | L17→L18 (Đúng) | Pass |
| U398-WB-03 | P3 | phase=namespace(can_tag_submissions='use_tags') | expected=False ¦ assert reviewer_can_create_tags(None, obj) is expected | L17→L19 (Sai); L19→L21 (Sai) | Pass |
