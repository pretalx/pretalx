# U277 · `OrgaTableMixin.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 662–670)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U277_OrgaTableMixin_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U277-WB-01 | `START → 1 → 3 → EXIT` | L665→L670 (Sai) |
| P2 | U277-WB-02 | `START → 1 → 2 → EXIT` | L665→L669 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U277-WB-01 | P1 | Kịch bản dựng trong test: orga table mixin get queryset falls back to super | assert ViewWithDefault().get_queryset() == "super-qs"; assert ViewWithoutTable().get_queryset() == "super-qs" | L665→L670 (Sai) | Pass |
| U277-WB-02 | P2 | Kịch bản dựng trong test: orga table mixin get queryset uses custom table base queryset | assert View().get_queryset() == ("custom-qs", "EVT", "USR") | L665→L669 (Đúng) | Pass |
