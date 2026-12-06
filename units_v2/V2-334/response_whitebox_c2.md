# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-334` (`InvitationView.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/event.py` (dòng 554–560)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_334_InvitationView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-334-WB-01 | `START → 1 → 2 → EXIT` | L555→L556 (Đúng) |
| P2 | V2-334-WB-02 | `START → 1 → 3 → EXIT` | L555→L560 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-334-WB-01 | P1 | `test_v2_334_c2_branch_true_not_anonymous` | view = InvitationView(); user = SimpleNamespace(is_anonymous=False); view.request = SimpleNamespace(user=user) (+5 thiết lập) | assert res.status_code == 302; assert res['Location'] == '/orga/event/'; accept_mock.assert_called_once_with(view.invitation, user=user) (+2 assert) | L555→L556 (Đúng) | Pass |
| V2-334-WB-02 | P2 | `test_v2_334_c2_branch_false_anonymous` | view = InvitationView(); view.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True)); super_mock = MagicMock(return_value='SUPER_POST') | assert view.post('a', b=1) == 'SUPER_POST'; super_mock.assert_called_once_with('a', b=1) | L555→L560 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_334_InvitationView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_334_InvitationView_post.py
# V2-334 (InvitationView.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import InvitationView

pytestmark = pytest.mark.unit


def test_v2_334_c2_branch_true_not_anonymous(monkeypatch):
    """Nhánh C2: L555→L556 (Đúng) - not self.request.user.is_anonymous là True."""
    view = InvitationView()
    user = SimpleNamespace(is_anonymous=False)
    view.request = SimpleNamespace(user=user)
    view.invitation = SimpleNamespace(email="x@example.com")

    accept_mock = MagicMock()
    promote_mock = MagicMock()
    info_mock = MagicMock()
    monkeypatch.setattr(event_views, "accept_team_invite", accept_mock)
    monkeypatch.setattr(event_views, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(event_views.messages, "info", info_mock)
    monkeypatch.setattr(event_views, "reverse", lambda name: "/orga/event/")

    res = view.post()

    assert res.status_code == 302
    assert res["Location"] == "/orga/event/"
    accept_mock.assert_called_once_with(view.invitation, user=user)
    promote_mock.assert_called_once_with(user, "x@example.com")
    info_mock.assert_called_once()


def test_v2_334_c2_branch_false_anonymous(monkeypatch):
    """Nhánh C2: L555→L560 (Sai) - not self.request.user.is_anonymous là False."""
    view = InvitationView()
    view.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True))
    super_mock = MagicMock(return_value="SUPER_POST")
    monkeypatch.setattr(InvitationView.__mro__[1], "post", super_mock, raising=False)

    assert view.post("a", b=1) == "SUPER_POST"
    super_mock.assert_called_once_with("a", b=1)
```
