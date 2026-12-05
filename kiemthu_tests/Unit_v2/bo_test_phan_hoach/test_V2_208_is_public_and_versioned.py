"""V2-208 (is_public_and_versioned) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `version`, `request.GET["v"]`, `request.event` (trạng thái `is_widget_visible`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-208 (is_public_and_versioned) — Bộ test Phân hoạch
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views import widget as widget_views
from pretalx.agenda.views.widget import is_public_and_versioned


def test_V2_208_BB_01(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={}, event=object())

    assert is_public_and_versioned(req, req.event, version="wip") is False
    vis.assert_not_called()


def test_V2_208_BB_02(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event, version=None) is False
    vis.assert_not_called()


def test_V2_208_BB_03(monkeypatch):
    vis = MagicMock(return_value=True)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={"v": "wip"}, event=object())

    assert is_public_and_versioned(req, req.event, version="v1") is True
    vis.assert_called_once_with(None, req.event)


def test_V2_208_BB_04(monkeypatch):
    vis = MagicMock(return_value=False)
    monkeypatch.setattr(widget_views, "is_widget_visible", vis)
    req = SimpleNamespace(GET={}, event=object())

    assert is_public_and_versioned(req, req.event, version="") is False
    vis.assert_called_once_with(None, req.event)
