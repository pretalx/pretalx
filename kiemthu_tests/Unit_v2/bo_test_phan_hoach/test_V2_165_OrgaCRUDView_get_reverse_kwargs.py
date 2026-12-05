"""V2-165 (OrgaCRUDView.get_reverse_kwargs) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.event`, `self.organiser`, `*args, **kwargs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-165 (OrgaCRUDView.get_reverse_kwargs) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common.views.generic import CRUDView, OrgaCRUDView

pytestmark = pytest.mark.unit


def _make_view(event=None, organiser=None):
    view = OrgaCRUDView.__new__(OrgaCRUDView)
    view.request = SimpleNamespace(event=event, organiser=organiser)
    return view


def test_V2_165_BB_01(monkeypatch):
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"pk": 1})
    view = _make_view(event=SimpleNamespace(slug="conf2026"), organiser=None)
    assert view.get_reverse_kwargs() == {"pk": 1, "event": "conf2026"}


def test_V2_165_BB_02(monkeypatch):
    received = []

    def fake_super(self, *args, **kwargs):
        received.append((args, kwargs))
        return {"pk": 2}

    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", fake_super)
    view = _make_view(
        event=SimpleNamespace(slug="conf2026"),
        organiser=SimpleNamespace(slug="org1"),
    )
    result = view.get_reverse_kwargs("a", extra=1)
    assert result == {"pk": 2, "event": "conf2026"}
    assert "organiser" not in result
    assert received == [(("a",), {"extra": 1})]


def test_V2_165_BB_03(monkeypatch):
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"pk": 3})
    view = _make_view(event=None, organiser=SimpleNamespace(slug="org1"))
    assert view.get_reverse_kwargs() == {"pk": 3, "organiser": "org1"}


def test_V2_165_BB_04(monkeypatch):
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"pk": 4})
    view = _make_view(event=None, organiser=None)
    assert view.get_reverse_kwargs() == {"pk": 4}
