# U323 · `DeleteAccountView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 635–642)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U323_DeleteAccountView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U323-WB-01 | `START → 1 → 2 → EXIT` | L636→L637 (Đúng) |
| P2 | U323-WB-02 | `START → 1 → 3 → EXIT` | L636→L641 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U323-WB-01 | P1 | Kịch bản dựng trong test: delete account view post confirmed | assert resp.status_code == 302; assert resp.content == b"/ev/"; assert deactivated == [request.user]; … (+2 assert) | L636→L637 (Đúng) | Pass |
| U323-WB-02 | P2 | Kịch bản dựng trong test: delete account view post unconfirmed | assert resp.status_code == 302; assert resp.content == b"/ev/me/?really"; assert msgs[0][0] == "error" | L636→L641 (Sai) | Pass |
