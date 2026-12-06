# V2-321 · `TestMailView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 69–106)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_321_TestMailView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-321-WB-01 | `START → 1 → 2 → EXIT` | L70→L71 (Đúng) |
| P2 | V2-321-WB-02 | `START → 1 → 3 → 5 → 6 → EXIT` | L70→L80 (Sai) |
| P3 | V2-321-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L70→L80 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-321-WB-01 | P1 | `test_test_mail_view_post_without_admins_shows_error` | recorded = _setup_test_mail(monkeypatch, settings, admins=[]); request = RequestFactory().post('/orga/admin/test_mail/'); response = admin_views.TestMailView().post(request) | assert response.status_code == 302; assert response.url == reverse('orga:admin.dashboard'); assert len(recorded['error']) == 1 (+2 assert) | L70→L71 (Đúng) | Pass |
| V2-321-WB-02 | P2 | `test_test_mail_view_post_logs_error_when_send_fails[exc0]` | Tham số (exc) = OSError('network down'); recorded = _setup_test_mail(monkeypatch, settings, admins=['admin@example.com'], apply_si…; request = RequestFactory().post('/orga/admin/test_mail/'); response = admin_views.Test… | assert response.status_code == 302; assert response.url == reverse('orga:admin.dashboard'); assert recorded['success'] == [] (+2 assert) | L70→L80 (Sai) | Pass |
| V2-321-WB-03 | P3 | `test_test_mail_view_post_logs_error_when_send_fails[exc1]` | Tham số (exc) = smtplib.SMTPException('smtp error'); recorded = _setup_test_mail(monkeypatch, settings, admins=['admin@example.com'], apply_si…; request = RequestFactory().post('/orga/admin/test_mail/'); response = admi… | assert response.status_code == 302; assert response.url == reverse('orga:admin.dashboard'); assert recorded['success'] == [] (+2 assert) | L70→L80 (Sai) | Pass |
