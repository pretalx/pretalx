# U251 · `is_only_reviewer` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/rules.py` (dòng 29–35)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U251_is_only_reviewer.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U251-WB-01 | `START → 1 → 2 → EXIT` | L32→L33 (Đúng) |
| P2 | U251-WB-02 | `START → 1 → 3 → EXIT` | L32→L34 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U251-WB-01 | P1 | user=None | expected=False ¦ assert rules.is_only_reviewer(user, obj) is expected | L32→L33 (Đúng) | Pass |
| U251-WB-02 | P2 | user=namespace(is_anonymous=False, get_permissions_for_event=<function <lambda> at 0… | expected=True ¦ assert rules.is_only_reviewer(user, obj) is expected | L32→L34 (Sai) | Pass |
