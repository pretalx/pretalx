# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-321` (`TestMailView.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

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

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_321_TestMailView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_321_TestMailView_post.py
# U287 (TestMailView.post) — Bộ test Hộp trắng (C2)
import smtplib
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from django.urls import reverse
from pretalx.orga.views import admin as admin_views


pytestmark = pytest.mark.unit

def _setup_test_mail(monkeypatch, settings, admins, apply_side_effect=None):
    recorded = {"error": [], "success": [], "apply": []}
    settings.ADMINS = admins

    monkeypatch.setattr(
        admin_views.messages,
        "error",
        lambda request, msg: recorded["error"].append(str(msg)),
    )
    monkeypatch.setattr(
        admin_views.messages,
        "success",
        lambda request, msg: recorded["success"].append(str(msg)),
    )

    def fake_apply(*, kwargs):
        recorded["apply"].append(kwargs)
        if apply_side_effect is not None:
            raise apply_side_effect

    monkeypatch.setattr(
        admin_views.task_send_transient,
        "apply",
        fake_apply,
    )
    return recorded


def test_test_mail_view_post_without_admins_shows_error(monkeypatch, settings):
    recorded = _setup_test_mail(monkeypatch, settings, admins=[])
    request = RequestFactory().post("/orga/admin/test_mail/")

    response = admin_views.TestMailView().post(request)

    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    assert len(recorded["error"]) == 1
    assert "No administrator email addresses" in recorded["error"][0]
    assert recorded["apply"] == []


@pytest.mark.parametrize(
    "exc",
    (OSError("network down"), smtplib.SMTPException("smtp error")),
)
def test_test_mail_view_post_logs_error_when_send_fails(
    monkeypatch, settings, exc
):
    recorded = _setup_test_mail(
        monkeypatch, settings, admins=["admin@example.com"], apply_side_effect=exc
    )
    request = RequestFactory().post("/orga/admin/test_mail/")

    response = admin_views.TestMailView().post(request)

    assert response.status_code == 302
    assert response.url == reverse("orga:admin.dashboard")
    assert recorded["success"] == []
    assert len(recorded["error"]) == 1
    assert str(exc) in recorded["error"][0]
```
