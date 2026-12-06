# V2-324 · `VerifyView.get_success_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 83–87)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_324_VerifyView_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-324-WB-01 | `START → 1 → 3 → EXIT` | L85→L87 (Sai) |
| P2 | V2-324-WB-02 | `START → 1 → 2 → EXIT` | L85→L86 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-324-WB-01 | P1 | `test_verify_view_get_success_url_builds_login_redirect_for_other_user` | captured = {}; view = VerifyView(); view.request = SimpleNamespace(user=SimpleNamespace(pk=1), session={}) (+1 thiết lập) | assert result == f"/login/?next={reverse('orga:event.list')}"; assert captured['args'] == (None, reverse('orga:event.list')) | L85→L87 (Sai) | Pass |
| V2-324-WB-02 | P2 | `test_verify_view_get_success_url_falls_back_to_event_list_for_same_user` | user = SimpleNamespace(pk=1); view = VerifyView(); view.request = SimpleNamespace(user=user, session={}) (+1 thiết lập) | assert result == reverse('orga:event.list') | L85→L86 (Đúng) | Pass |
