# V2-017 · `HierarkeyMixin.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 113–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_017_HierarkeyMixin_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 21`, `E = 27`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-017-WB-01 | `START → 1 → 2 → 1 → EXIT → 3 → 4 → 3 → 8 → 5 → 6 → 5 → 7 → 8 → 9 → 8 → 10 → 11 → 10 → 15 → 12 → 13 → 12 → 14 → 15 → 16 → 15 → 17 → 1 → 17 → 18 → EXIT` | L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L119→L121 (Đúng); L119→L132 (Sai); L122→L123 (Đúng); L122→L129 (Sai); L132→L134 (Đúng); L132→L135 (Sai); L135→L137 (Đúng); L135→L144 (Sai); L138→L139 (Đúng); L138→L143 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L116 (Sai); L146→L147 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-017-WB-01 | P1 | `test_hierarkey_mixin_save_covers_all_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_017_HierarkeyMixin_save.py` | L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L119→L121 (Đúng); L119→L132 (Sai); L122→L123 (Đúng); L122→L129 (Sai); L132→L134 (Đúng); L132→L135 (Sai); L135→L137 (Đúng); L135→L144 (Sai); L138→L139 (Đúng); L138→L143 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L116 (Sai); L146→L147 (Đúng) | Pass |
