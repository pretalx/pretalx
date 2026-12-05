# V2-165 (OrgaCRUDView.get_reverse_kwargs) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.views.generic import CRUDView, OrgaCRUDView

pytestmark = pytest.mark.unit


def _make_view(event=None, organiser=None):
    view = OrgaCRUDView.__new__(OrgaCRUDView)
    view.request = SimpleNamespace(event=event, organiser=organiser)
    return view


def test_c2_branch_event_true(monkeypatch):
    # Phủ nhánh 1: L798->L799 (self.event Đúng)
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"base": 1})
    view = _make_view(event=SimpleNamespace(slug="ev-slug"), organiser=SimpleNamespace(slug="org-slug"))
    assert view.get_reverse_kwargs() == {"base": 1, "event": "ev-slug"}


def test_c2_branch_event_false_organiser_true(monkeypatch):
    # Phủ nhánh 2: L798->L800 (self.event Sai) và nhánh 3: L800->L801 (self.organiser Đúng)
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"base": 2})
    view = _make_view(event=None, organiser=SimpleNamespace(slug="org-slug"))
    assert view.get_reverse_kwargs() == {"base": 2, "organiser": "org-slug"}


def test_c2_branch_event_false_organiser_false(monkeypatch):
    # Phủ nhánh 2: L798->L800 (self.event Sai) và nhánh 4: L800->L802 (self.organiser Sai)
    monkeypatch.setattr(CRUDView, "get_reverse_kwargs", lambda self, *a, **kw: {"base": 3})
    view = _make_view(event=None, organiser=None)
    assert view.get_reverse_kwargs() == {"base": 3}
