# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-329` (`TrackView.delete_handler`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 731–743)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_329_TrackView_delete_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-329-WB-01 | `START → 1 → 3 → 4 → EXIT` | L732→L737 (Sai) |
| P2 | V2-329-WB-02 | `START → 1 → 2 → EXIT` | L732→L733 (Đúng) |
| P3 | V2-329-WB-03 | `START → 1 → 3 → EXIT` | L732→L737 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-329-WB-01 | P1 | `test_v2_329_c2_branch_false_protected_error` | view = TrackView(); view.object = SimpleNamespace(pk=3); view.delete_view = MagicMock(return_value='DEL_VIEW_FALLBACK') (+3 thiết lập) | assert view.delete_handler(req) == 'DEL_VIEW_FALLBACK'; err_mock.assert_called_once(); view.delete_view.assert_called_once_with(req) | L732→L737 (Sai) | Pass |
| V2-329-WB-02 | P2 | `test_v2_329_c2_branch_true_cannot_delete` | view = TrackView(); view.object = SimpleNamespace(pk=1); view.delete_view = MagicMock(return_value='DEL_VIEW') (+2 thiết lập) | assert view.delete_handler(req, 'a', k=2) == 'DEL_VIEW'; err_mock.assert_called_once(); view.delete_view.assert_called_once_with(req, 'a', k=2) | L732→L733 (Đúng) | Pass |
| V2-329-WB-03 | P3 | `test_v2_329_c2_branch_false_super_succeeds` | view = TrackView(); view.object = SimpleNamespace(pk=2); view.delete_view = MagicMock(return_value='DEL_VIEW') (+2 thiết lập) | assert view.delete_handler(req, 'a', k=2) == 'SUPER_OK'; super_mock.assert_called_once_with(req, 'a', k=2) | L732→L737 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_329_TrackView_delete_handler.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_329_TrackView_delete_handler.py
# V2-329 (TrackView.delete_handler) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.db.models.deletion import ProtectedError

from pretalx.orga.views import cfp as cfp_views
from pretalx.orga.views.cfp import TrackView

pytestmark = pytest.mark.unit


def test_v2_329_c2_branch_true_cannot_delete(monkeypatch):
    """Nhánh C2: L732→L733 (Đúng) - not can_delete_track(self.object) là True."""
    view = TrackView()
    view.object = SimpleNamespace(pk=1)
    view.delete_view = MagicMock(return_value="DEL_VIEW")
    err_mock = MagicMock()

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: False)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)

    req = SimpleNamespace()
    assert view.delete_handler(req, "a", k=2) == "DEL_VIEW"
    err_mock.assert_called_once()
    view.delete_view.assert_called_once_with(req, "a", k=2)


def test_v2_329_c2_branch_false_super_succeeds(monkeypatch):
    """Nhánh C2: L732→L737 (Sai) - can_delete_track là True và super().delete_handler thành công."""
    view = TrackView()
    view.object = SimpleNamespace(pk=2)
    view.delete_view = MagicMock(return_value="DEL_VIEW")
    super_mock = MagicMock(return_value="SUPER_OK")

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.delete_handler(req, "a", k=2) == "SUPER_OK"
    super_mock.assert_called_once_with(req, "a", k=2)


def test_v2_329_c2_branch_false_protected_error(monkeypatch):
    """Nhánh C2: L732→L737 (Sai) + except ProtectedError (L739)."""
    view = TrackView()
    view.object = SimpleNamespace(pk=3)
    view.delete_view = MagicMock(return_value="DEL_VIEW_FALLBACK")
    err_mock = MagicMock()
    super_mock = MagicMock(side_effect=ProtectedError("protected", set()))

    monkeypatch.setattr(cfp_views, "can_delete_track", lambda obj: True)
    monkeypatch.setattr(cfp_views.messages, "error", err_mock)
    monkeypatch.setattr(TrackView.__mro__[1], "delete_handler", super_mock, raising=False)

    req = SimpleNamespace()
    assert view.delete_handler(req) == "DEL_VIEW_FALLBACK"
    err_mock.assert_called_once()
    view.delete_view.assert_called_once_with(req)
```
