# V2-179 · `MailDelete.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 250–276)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_179_MailDelete_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-179-WB-01 | `START → 1 → 2 → EXIT` | L253→L254 (Đúng) |
| P2 | V2-179-WB-02 | `START → 1 → 3 → 4 → 3 → 5 → EXIT` | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) |
| P3 | V2-179-WB-03 | `START → 1 → 3 → 4 → 3 → 5 → EXIT` | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-179-WB-01 | P1 | `test_V2_179_C2_01_empty_mails_true_branch` | view, request, _, err_mock, suc_mock = _setup(monkeypatch, 0); resp = MailDelete.post(view, request) | assert resp.status_code == 302; assert resp.url == '/orga/outbox/'; err_mock.assert_called_once() (+1 assert) | L253→L254 (Đúng) | Pass |
| V2-179-WB-02 | P2 | `test_V2_179_C2_02_one_mail_loop_enter_and_exit` | view, request, mail_list, err_mock, suc_mock = _setup(monkeypatch, 1); resp = MailDelete.post(view, request) | assert resp.status_code == 302; assert resp.url == '/orga/outbox/'; mail_list[0].log_action.assert_called_once_with('pretalx.mail.delete', person=request.user, orga=True) (+3 assert) | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) | Pass |
| V2-179-WB-03 | P3 | `test_V2_179_C2_03_two_mails_loop_multiple_iterations` | view, request, mail_list, _, suc_mock = _setup(monkeypatch, 2); resp = MailDelete.post(view, request) | assert resp.status_code == 302; suc_mock.assert_called_once_with(request, '2 emails have been discarded.') | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) | Pass |
