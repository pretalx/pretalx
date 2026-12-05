# U143 · `CfPEditorMixin._get_ordered_field_keys` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 961–973)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U143_CfPEditorMixin__get_ordered_field_keys.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U143-WB-01 | `START → 1 → 2 → 1 → 8 → 3 → 4 → 3 → 9 → 4 → 3 → 4 → 5 → 6 → 5 → 7 → EXIT` | L963→L964 (Đúng); L963→L972 (Sai); L965→L966 (lặp); L965→L973 (thoát vòng lặp); L966→L965 (Sai); L966→L967 (Đúng); L967→L968 (Đúng); L967→L970 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U143-WB-01 | P1 | Kịch bản dựng trong test: cfp editor mixin get ordered field keys | assert mixin._get_ordered_field_keys([], ["a", "b"]) == ["a", "b"]; assert ordered == ["a", "b", "c"] | L963→L964 (Đúng); L963→L972 (Sai); L965→L966 (lặp); L965→L973 (thoát vòng lặp); L966→L965 (Sai); L966→L967 (Đúng); L967→L968 (Đúng); L967→L970 (Sai) | Pass |
