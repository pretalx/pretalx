# V2-017 · `HierarkeyMixin.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 113–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_017_HierarkeyMixin_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 29`, `V(G) = 11`, `C2 = 16/16 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-017-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 2 → EXIT ; START → 1 → 2 → 3 → 8 → 9 → 2 → EXIT ; START → 1 → 2 → 3 → 4 → 7 → 2 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 7 → 2 → EXIT ; START → 1 → 2 → 3 → 8 → 10 → 11 → 12 → 13 → 14 → 2 → EXIT ; START → 1 → 2 → 3 → 8 → 10 → 15 → 16 → 2 → EXIT ; START → 1 → 2 → 3 → 8 → 10 → 11 → 14 → 2 → EXIT ; START → 1 → 2 → 3 → 8 → 10 → 11 → 12 → 14 → 2 → EXIT ; START → 1 → 2 → 3 → 8 → 10 → 15 → 17 → 2 → EXIT ; START → 1 → 2 → 3 → 8 → 10 → 15 → 17 → 18 → 2 → EXIT` | L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L119→L121 (Đúng); L119→L132 (Sai); L122→L123 (Đúng); L122→L129 (Sai); L132→L134 (Đúng); L132→L135 (Sai); L135→L137 (Đúng); L135→L144 (Sai); L138→L139 (Đúng); L138→L143 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L116 (Sai); L146→L147 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-017-WB-01 | P1 | `test_hierarkey_mixin_save_covers_all_branches` | settings = _FakeSettings({'upload_replace': File(None, name='old_ok.png'), 'upload_err': …; obj = SimpleNamespace(settings=settings, pk=10, _meta=SimpleNamespace(model_name='event')); deleted_paths = [] (+7 thiết lập) | assert form.super_saved is True; assert deleted_paths == ['old_ok.png', 'old_err.png', 'del_ok.png', 'del_err.png']; assert len(saved_files) == 3 (+6 assert) | L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L119→L121 (Đúng); L119→L132 (Sai); L122→L123 (Đúng); L122→L129 (Sai); L132→L134 (Đúng); L132→L135 (Sai); L135→L137 (Đúng); L135→L144 (Sai); L138→L139 (Đúng); L138→L143 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L116 (Sai); L146→L147 (Đúng) | Pass |
