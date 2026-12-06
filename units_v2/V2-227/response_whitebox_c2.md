# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-227` (`VerifyView.get_success_url`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/cfp/views/auth.py` (dòng 45–51)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_227_VerifyView_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-227-WB-01 | `START → 1 → 2 → EXIT` | L49→L50 (Đúng) |
| P2 | V2-227-WB-02 | `START → 1 → 2 → EXIT` | L49→L50 (Đúng) |
| P3 | V2-227-WB-03 | `START → 1 → 3 → EXIT` | L49→L51 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-227-WB-01 | P1 | `test_v2_227_c2_branch_l49_true_uses_session_next` | user = SimpleNamespace(pk=1); session = {'verification_next': '/ev/next/'}; view = SimpleNamespace(request=SimpleNamespace(user=user, event=SimpleNamespace(slug='ev'… | assert VerifyView.get_success_url(view, user) == '/ev/next/'; assert 'verification_next' not in session | L49→L50 (Đúng) | Pass |
| V2-227-WB-02 | P2 | `test_v2_227_c2_branch_l49_true_falls_back_to_target` | user = SimpleNamespace(pk=1); view = SimpleNamespace(request=SimpleNamespace(user=user, event=SimpleNamespace(slug='ev'… | assert VerifyView.get_success_url(view, user) == '/ev/me/submissions/' | L49→L50 (Đúng) | Pass |
| V2-227-WB-03 | P3 | `test_v2_227_c2_branch_l49_false_login_redirect` | view = SimpleNamespace(request=SimpleNamespace(user=SimpleNamespace(pk=1), event=SimpleNa… | assert VerifyView.get_success_url(view, SimpleNamespace(pk=2)) == '/ev/login/?next=/ev/me/submissions/' | L49→L51 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_227_VerifyView_get_success_url.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_227_VerifyView_get_success_url.py
# V2-227 (VerifyView.get_success_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest

from pretalx.cfp.views import auth as auth_views
from pretalx.cfp.views.auth import VerifyView

pytestmark = pytest.mark.unit


def test_v2_227_c2_branch_l49_true_uses_session_next(monkeypatch):
    """Nhánh L49->L50 (Đúng): request.user == user với verification_next trong session."""
    monkeypatch.setattr(
        auth_views, "reverse", lambda name, kwargs: f"/{kwargs['event']}/me/submissions/"
    )
    user = SimpleNamespace(pk=1)
    session = {"verification_next": "/ev/next/"}
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user, event=SimpleNamespace(slug="ev"), session=session
        )
    )

    assert VerifyView.get_success_url(view, user) == "/ev/next/"
    assert "verification_next" not in session


def test_v2_227_c2_branch_l49_true_falls_back_to_target(monkeypatch):
    """Nhánh L49->L50 (Đúng): request.user == user nhưng không có verification_next -> target."""
    monkeypatch.setattr(
        auth_views, "reverse", lambda name, kwargs: f"/{kwargs['event']}/me/submissions/"
    )
    user = SimpleNamespace(pk=1)
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=user, event=SimpleNamespace(slug="ev"), session={}
        )
    )

    assert VerifyView.get_success_url(view, user) == "/ev/me/submissions/"


def test_v2_227_c2_branch_l49_false_login_redirect(monkeypatch):
    """Nhánh L49->L51 (Sai): request.user != user -> build_login_redirect_url."""
    monkeypatch.setattr(
        auth_views, "reverse", lambda name, kwargs: f"/{kwargs['event']}/me/submissions/"
    )
    monkeypatch.setattr(
        auth_views,
        "build_login_redirect_url",
        lambda event, target: f"/{event.slug}/login/?next={target}",
    )
    view = SimpleNamespace(
        request=SimpleNamespace(
            user=SimpleNamespace(pk=1),
            event=SimpleNamespace(slug="ev"),
            session={},
        )
    )

    assert (
        VerifyView.get_success_url(view, SimpleNamespace(pk=2))
        == "/ev/login/?next=/ev/me/submissions/"
    )
```
