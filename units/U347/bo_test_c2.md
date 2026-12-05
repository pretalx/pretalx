# U347 · `OrgaTableMixin.get_table_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 704–710)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U347_OrgaTableMixin_get_table_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U347-WB-01 | `START → 1 → 2 → EXIT` | L708→L709 (Đúng) |
| P2 | U347-WB-02 | `START → 1 → 3 → EXIT` | L708→L710 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U347-WB-01 | P1 | filterset='FS' | expect_filterset=True ¦ assert kwargs["existing"] == 1; assert kwargs["event"] == "EVT"; assert kwargs["user"] == "USR"; … (+2 assert) | L708→L709 (Đúng) | Pass |
| U347-WB-02 | P2 | filterset=None | expect_filterset=False ¦ assert kwargs["existing"] == 1; assert kwargs["event"] == "EVT"; assert kwargs["user"] == "USR"; … (+2 assert) | L708→L710 (Sai) | Pass |
