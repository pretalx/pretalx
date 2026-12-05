# U161 · `OrgaTableMixin.get_paginate_by` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 672–686)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U161_OrgaTableMixin_get_paginate_by.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U161-WB-01 | `START → 1 → 3 → 5 → EXIT` | L677→L679 (Sai); L679→L681 (Sai) |
| P2 | U161-WB-02 | `START → 1 → 3 → 4 → EXIT` | L677→L679 (Sai); L679→L680 (Đúng) |
| P3 | U161-WB-03 | `START → 1 → 2 → EXIT` | L677→L678 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U161-WB-01 | P1 | Kịch bản dựng trong test: orga table mixin get paginate by falls back to paginate by and default | assert ViewWithPaginateBy().get_paginate_by() == 30; assert ViewDefault().get_paginate_by() == OrgaTableMixin.DEFAULT_PAGINATION | L677→L679 (Sai); L679→L681 (Sai) | Pass |
| U161-WB-02 | P2 | Kịch bản dựng trong test: orga table mixin get paginate by prefers requested size over saved | assert View().get_paginate_by() == 40 | L677→L679 (Sai); L679→L680 (Đúng) | Pass |
| U161-WB-03 | P3 | Kịch bản dựng trong test: orga table mixin get paginate by returns none when table class without saved size | assert View().get_paginate_by() is None | L677→L678 (Đúng) | Pass |
