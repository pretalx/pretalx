# V2-016 · `ProfileView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 141–199)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_016_ProfileView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 24`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)
- Số ca kiểm thử thực tế: **8 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-016-WB-01 | `START → 1 → 2 → EXIT` | L142→L143 (Đúng) |
| P2 | V2-016-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 15 → EXIT` | L142→L146 (Sai); L146→L147 (Đúng); L154→L155 (Đúng); L160→L161 (Đúng) |
| P3 | V2-016-WB-03 | `START → 1 → 3 → 4 → 6 → 15 → EXIT` | L142→L146 (Sai); L146→L147 (Đúng); L154→L160 (Sai); L160→L198 (Sai) |
| P4 | V2-016-WB-04 | `START → 1 → 3 → 8 → 9 → 10 → 15 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L176 (Đúng) |
| P5 | V2-016-WB-05 | `START → 1 → 3 → 8 → 9 → 15 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L198 (Sai) |
| P6 | V2-016-WB-06 | `START → 1 → 3 → 8 → 11 → 12 → 13 → 15 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L188 (Đúng) |
| P7 | V2-016-WB-07 | `START → 1 → 3 → 8 → 11 → 12 → 15 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L198 (Sai) |
| P8 | V2-016-WB-08 | `START → 1 → 3 → 8 → 11 → 14 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L196 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-016-WB-01 | P1 | `test_profile_view_post_cancel_email_change` | view, request, _, msgs, redirects, _ = _make_profile_post_view(monkeypatch, data={'form':…; cancelled = []; resp = view.post(request) | assert resp.status_code == 302; assert cancelled == [request.user]; assert redirects == [('cfp:event.user.view', {'event': 'ev'})] (+1 assert) | L142→L143 (Đúng) | Pass |
| V2-016-WB-02 | P2 | `test_profile_view_post_login_form[True-changed_data0]` | Tham số (email_change_requested, changed_data) = (True, ['contact_email']); view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch); saved = []; view.__dict__['login_form'] = SimpleNamespace(is_… | assert resp.status_code == 302; assert saved == [True]; assert redirects == [('cfp:event.user.view', {'event': 'ev'})] (+2 assert) | L142→L146 (Sai); L146→L147 (Đúng); L154→L155 (Đúng); L160→L161 (Đúng) | Pass |
| V2-016-WB-03 | P3 | `test_profile_view_post_login_form[False-changed_data1]` | Tham số (email_change_requested, changed_data) = (False, []); view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch); saved = []; view.__dict__['login_form'] = SimpleNamespace(is_bound=True, is… | assert resp.status_code == 302; assert saved == [True]; assert redirects == [('cfp:event.user.view', {'event': 'ev'})] (+2 assert) | L142→L146 (Sai); L146→L147 (Đúng); L154→L160 (Sai); L160→L198 (Sai) | Pass |
| V2-016-WB-04 | P4 | `test_profile_view_post_profile_form[True]` | Tham số (has_changed) = True; view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch); saved = []; view.__dict__['profile_form'] = SimpleNamespace(is_bound=True, is_valid=lambda: True, sav… (+1 … | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L176 (Đúng) | Pass |
| V2-016-WB-05 | P5 | `test_profile_view_post_profile_form[False]` | Tham số (has_changed) = False; view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch); saved = []; view.__dict__['profile_form'] = SimpleNamespace(is_bound=True, is_valid=lambda: True, sav… (+1… | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L198 (Sai) | Pass |
| V2-016-WB-06 | P6 | `test_profile_view_post_questions_form[True]` | Tham số (has_changed) = True; view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch); saved = []; view.__dict__['questions_form'] = SimpleNamespace(is_bound=True, is_valid=lambda: True, s… (+1 … | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L188 (Đúng) | Pass |
| V2-016-WB-07 | P7 | `test_profile_view_post_questions_form[False]` | Tham số (has_changed) = False; view, request, _, msgs, redirects, logged = _make_profile_post_view(monkeypatch); saved = []; view.__dict__['questions_form'] = SimpleNamespace(is_bound=True, is_valid=lambda: True, s… (+1… | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L198 (Sai) | Pass |
| V2-016-WB-08 | P8 | `test_profile_view_post_falls_back_to_super_get` | view, request, _, _, _, _ = _make_profile_post_view(monkeypatch); resp = view.post(request) | assert resp.status_code == 200; assert resp.content == b'get-ok' | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L196 (Sai) | Pass |
