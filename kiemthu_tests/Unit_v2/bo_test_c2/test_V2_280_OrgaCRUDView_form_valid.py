# V2-280 (OrgaCRUDView.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace

import pytest
from django.db import transaction
from pretalx.common.views.generic import OrgaCRUDView

pytestmark = pytest.mark.unit


def _stub_deps(monkeypatch):
    calls = []
    sentinel = object()
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    base_cls = next(
        cls for cls in OrgaCRUDView.__mro__[1:] if "form_valid" in cls.__dict__
    )

    def fake_super(self, form, **kwargs):
        calls.append((form, kwargs))
        return sentinel

    monkeypatch.setattr(base_cls, "form_valid", fake_super)
    return calls, sentinel


def test_c2_branch_event_true(monkeypatch):
    # Phủ nhánh L824→L825 (Đúng)
    calls, sentinel = _stub_deps(monkeypatch)
    event = SimpleNamespace(slug="ev")
    view = OrgaCRUDView()
    view.request = SimpleNamespace(event=event)
    form = SimpleNamespace(instance=SimpleNamespace(event=None))

    res = view.form_valid(form, commit=True)

    assert res is sentinel
    assert form.instance.event is event
    assert calls == [(form, {"commit": True})]


def test_c2_branch_event_false(monkeypatch):
    # Phủ nhánh L824→L826 (Sai)
    calls, sentinel = _stub_deps(monkeypatch)
    view = OrgaCRUDView()
    view.request = SimpleNamespace(event=None)
    form = SimpleNamespace(instance=SimpleNamespace(event="keep"))

    res = view.form_valid(form)

    assert res is sentinel
    assert form.instance.event == "keep"
    assert calls == [(form, {})]
