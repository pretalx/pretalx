# U070 · `HierarkeyMixin.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 113–147)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U070_HierarkeyMixin_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 21`, `E = 27`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U070-WB-01 | `START → 2 → 3 → 2 → EXIT → 3 → 4 → 3 → 9 → 4 → 5 → 4 → 7 → 9 → 10 → 9 → 11 → 12 → 11 → 16 → 12 → 13 → 12 → 15 → 16 → 17 → 16 → 18 → 2 → 18 → 19 → EXIT` | L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L119→L121 (Đúng); L119→L132 (Sai); L122→L123 (Đúng); L122→L129 (Sai); L132→L134 (Đúng); L132→L135 (Sai); L135→L137 (Đúng); L135→L144 (Sai); L138→L139 (Đúng); L138→L143 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L116 (Sai); L146→L147 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U070-WB-01 | P1 | Kịch bản dựng trong test: hierarkey mixin save covers all branches | assert form.super_saved is True; assert deleted_paths == ["old_ok.png", "old_err.png", "del_ok.png", "del_err.png"]; assert len(saved_files) == 3; … (+6 assert) | L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L119→L121 (Đúng); L119→L132 (Sai); L122→L123 (Đúng); L122→L129 (Sai); L132→L134 (Đúng); L132→L135 (Sai); L135→L137 (Đúng); L135→L144 (Sai); L138→L139 (Đúng); L138→L143 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L116 (Sai); L146→L147 (Đúng) | Pass |
