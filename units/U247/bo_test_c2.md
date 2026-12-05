# U247 · `ReviewTable.get_can_see_all_reviews` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 712–715)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U247_ReviewTable_get_can_see_all_reviews.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U247-WB-01 | `START → 1 → 2 → EXIT` | L713→L714 (Đúng) |
| P2 | U247-WB-02 | `START → 1 → 3 → EXIT` | L713→L715 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U247-WB-01 | P1 | event=None; user=namespace(pk=1) | expected=False ¦ assert ReviewTable.get_can_see_all_reviews(event, user) is expected | L713→L714 (Đúng) | Pass |
| U247-WB-02 | P2 | event=namespace(pk=1); user=namespace(pk=2, has_perm=<function <lambda> at 0x00000229EAE0DD00>) | expected=True ¦ assert ReviewTable.get_can_see_all_reviews(event, user) is expected | L713→L715 (Sai) | Pass |
