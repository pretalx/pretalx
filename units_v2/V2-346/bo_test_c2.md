# V2-346 · `OrganiserDetail.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_346_OrganiserDetail_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-346-WB-01 | `START → 1 → 2 → 3 → EXIT` | L338→L341 (Đúng) |
| P2 | V2-346-WB-02 | `START → 1 → 3 → EXIT` | L338→L342 (Sai) |
| P3 | V2-346-WB-03 | `START → 1 → 3 → EXIT` | L338→L342 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-346-WB-01 | P1 | `test_organiser_detail_get_context_data_admin_with_organiser` | view = OrganiserDetail(); view.request = SimpleNamespace(user=SimpleNamespace(is_administrator=True, has_perm=lambd…; ctx = view.get_context_data() | assert ctx['submit_buttons_extra'] == ['delete:/orga/org/delete/']; assert ctx['submit_buttons'] == ['save-btn'] | L338→L341 (Đúng) | Pass |
| V2-346-WB-02 | P2 | `test_organiser_detail_get_context_data_without_delete_button[False-True]` | Tham số (is_admin, has_organiser) = (False, True); view = OrganiserDetail(); request = SimpleNamespace(user=SimpleNamespace(is_administrator=is_admin, has_perm=lambda…; view.request = request (+1 thiết lập) | assert 'submit_buttons_extra' not in ctx; assert ctx['submit_buttons'] == ['save-btn'] | L338→L342 (Sai) | Pass |
| V2-346-WB-03 | P3 | `test_organiser_detail_get_context_data_without_delete_button[True-False]` | Tham số (is_admin, has_organiser) = (True, False); view = OrganiserDetail(); request = SimpleNamespace(user=SimpleNamespace(is_administrator=is_admin, has_perm=lambda…; view.request = request (+1 thiết lập) | assert 'submit_buttons_extra' not in ctx; assert ctx['submit_buttons'] == ['save-btn'] | L338→L342 (Sai) | Pass |
