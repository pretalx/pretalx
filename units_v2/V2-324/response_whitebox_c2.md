# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-324` (`VerifyView.get_success_url`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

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

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_324_VerifyView_get_success_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_324_VerifyView_get_success_url.py
# U288 (VerifyView.get_success_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from django.urls import reverse
from django.views.generic import FormView
from pretalx.orga.views import auth as auth_views
from pretalx.orga.views.auth import RecoverView, VerifyView


pytestmark = pytest.mark.unit


def test_verify_view_get_success_url_falls_back_to_event_list_for_same_user():
    user = SimpleNamespace(pk=1)
    view = VerifyView()
    view.request = SimpleNamespace(user=user, session={})

    result = view.get_success_url(user)

    assert result == reverse("orga:event.list")


def test_verify_view_get_success_url_builds_login_redirect_for_other_user(monkeypatch):
    captured = {}

    def fake_build_login_redirect_url(request, target):
        captured["args"] = (request, target)
        return "/login/?next=" + target

    monkeypatch.setattr(
        auth_views, "build_login_redirect_url", fake_build_login_redirect_url
    )

    view = VerifyView()
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1), session={})

    result = view.get_success_url(SimpleNamespace(pk=2))

    assert result == f"/login/?next={reverse('orga:event.list')}"
    assert captured["args"] == (None, reverse("orga:event.list"))
```
