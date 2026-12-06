# V2-061 · `PermissionRequired.permission_action` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 175–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_061_PermissionRequired_permission_action.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-061-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L181 (Đúng) |
| P2 | V2-061-WB-02 | `START → 1 → 2 → 3 → 5 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L182 (Sai) |
| P3 | V2-061-WB-03 | `START → 1 → 2 → 6 → 7 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L183 (Sai); L183→L185 (Đúng) |
| P4 | V2-061-WB-04 | `START → 1 → 2 → 6 → 8 → EXIT ; START → 1 → 9 → 10 → EXIT` | L177→L178 (Đúng); L178→L183 (Sai); L183→L186 (Sai) |
| P5 | V2-061-WB-05 | `START → 1 → 9 → 10 → EXIT` | L177→L187 (Sai); L187→L188 (Đúng) |
| P6 | V2-061-WB-06 | `START → 1 → 9 → 11 → EXIT` | L177→L187 (Sai); L187→L189 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-061-WB-01 | P1 | `test_c2_kwargs_no_id_create_perm_denied_raises_404` | view = _make_view(kwargs={'event': 'demo'}, create_perm='perm.create', allowed=()); _ = view.permission_action | Ném ngoại lệ (pytest.raises(Http404)) | L177→L178 (Đúng); L178→L180 (Đúng); L180→L181 (Đúng) | Pass |
| V2-061-WB-02 | P2 | `test_c2_kwargs_no_id_create_perm_allowed_returns_create` | view = _make_view(kwargs={'event': 'demo'}, create_perm='perm.create', allowed=('perm.cre… | assert view.permission_action == 'create' | L177→L178 (Đúng); L178→L180 (Đúng); L180→L182 (Sai) | Pass |
| V2-061-WB-03 | P3 | `test_c2_kwargs_no_id_no_create_perm_write_allowed` | view = _make_view(kwargs={'event': 'demo'}, create_perm=None, allowed=('event.update',)) | assert view.permission_action == 'create' | L177→L178 (Đúng); L178→L183 (Sai); L183→L185 (Đúng) | Pass |
| V2-061-WB-04 | P4 | `test_c2_kwargs_no_id_no_create_perm_write_denied` | view = _make_view(kwargs={'event': 'demo'}, create_perm=None, allowed=()) | assert view.permission_action == 'view' | L177→L178 (Đúng); L178→L183 (Sai); L183→L186 (Sai) | Pass |
| V2-061-WB-05 | P5 | `test_c2_kwargs_with_pk_write_allowed` | view = _make_view(kwargs={'pk': 10}, allowed=('event.update',)) | assert view.permission_action == 'edit' | L177→L187 (Sai); L187→L188 (Đúng) | Pass |
| V2-061-WB-06 | P6 | `test_c2_kwargs_empty_write_denied` | view = _make_view(kwargs={}, allowed=()) | assert view.permission_action == 'view' | L177→L187 (Sai); L187→L189 (Sai) | Pass |
