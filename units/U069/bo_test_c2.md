# U069 · `ProfileView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 141–199)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U069_ProfileView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 24`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U069-WB-01 | `START → 1 → 3 → 8 → 11 → 12 → 15 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L198 (Sai) |
| P2 | U069-WB-02 | `START → 1 → 3 → 4 → 6 → 15 → EXIT` | L142→L146 (Sai); L146→L147 (Đúng); L154→L160 (Sai); L160→L198 (Sai) |
| P3 | U069-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → 7 → EXIT` | L142→L146 (Sai); L146→L147 (Đúng); L154→L155 (Đúng); L160→L161 (Đúng) |
| P4 | U069-WB-04 | `START → 1 → 3 → 8 → 9 → 15 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L198 (Sai) |
| P5 | U069-WB-05 | `START → 1 → 2 → EXIT` | L142→L143 (Đúng) |
| P6 | U069-WB-06 | `START → 1 → 3 → 8 → 11 → 14 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L196 (Sai) |
| P7 | U069-WB-07 | `START → 1 → 3 → 8 → 9 → 10 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L176 (Đúng) |
| P8 | U069-WB-08 | `START → 1 → 3 → 8 → 11 → 12 → 13 → EXIT` | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L188 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U069-WB-01 | P1 | has_changed=False | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L198 (Sai) | Pass |
| U069-WB-02 | P2 | email_change_requested=False; changed_data=[] | assert resp.status_code == 302; assert saved == [True]; assert redirects == [("cfp:event.user.view", {"event": "ev"})]; … (+2 assert) | L142→L146 (Sai); L146→L147 (Đúng); L154→L160 (Sai); L160→L198 (Sai) | Pass |
| U069-WB-03 | P3 | email_change_requested=True; changed_data=['contact_email'] | assert resp.status_code == 302; assert saved == [True]; assert redirects == [("cfp:event.user.view", {"event": "ev"})]; … (+2 assert) | L142→L146 (Sai); L146→L147 (Đúng); L154→L155 (Đúng); L160→L161 (Đúng) | Pass |
| U069-WB-04 | P4 | has_changed=False | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L198 (Sai) | Pass |
| U069-WB-05 | P5 | Kịch bản dựng trong test: profile view post cancel email change | assert resp.status_code == 302; assert cancelled == [request.user]; assert redirects == [("cfp:event.user.view", {"event": "ev"})]; … (+1 assert) | L142→L143 (Đúng) | Pass |
| U069-WB-06 | P6 | Kịch bản dựng trong test: profile view post falls back to super get | assert resp.status_code == 200; assert resp.content == b"get-ok" | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L196 (Sai) | Pass |
| U069-WB-07 | P7 | has_changed=True | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L168 (Đúng); L175→L176 (Đúng) | Pass |
| U069-WB-08 | P8 | has_changed=True | assert resp.status_code == 302; assert saved == [True]; assert bool(logged) is has_changed; … (+2 assert) | L142→L146 (Sai); L146→L167 (Sai); L167→L183 (Sai); L183→L184 (Đúng); L187→L188 (Đúng) | Pass |
