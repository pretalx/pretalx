"""V2-280 (OrgaCRUDView.form_valid) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.event`, `form` / `**kwargs` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-280 (OrgaCRUDView.form_valid) — Bộ test Phân hoạch
from types import SimpleNamespace

from django.db import transaction
from pretalx.common.views.generic import OrgaCRUDView


def _stub_atomic_and_super(monkeypatch, super_calls, sentinel):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *a: None)
    base_cls = next(
        cls for cls in OrgaCRUDView.__mro__[1:] if "form_valid" in cls.__dict__
    )

    def fake_super_form_valid(self, form, **kwargs):
        super_calls.append((form, kwargs))
        return sentinel

    monkeypatch.setattr(base_cls, "form_valid", fake_super_form_valid)


def test_V2_280_BB_01_sets_event_when_view_has_event(monkeypatch):
    super_calls = []
    sentinel = object()
    _stub_atomic_and_super(monkeypatch, super_calls, sentinel)

    event = SimpleNamespace(slug="conf-2026")
    view = OrgaCRUDView()
    view.request = SimpleNamespace(event=event)
    form = SimpleNamespace(instance=SimpleNamespace(event=None))

    result = view.form_valid(form, extra=1)

    assert form.instance.event is event
    assert result is sentinel
    assert super_calls == [(form, {"extra": 1})]


def test_V2_280_BB_02_does_not_set_event_when_view_has_no_event(monkeypatch):
    super_calls = []
    sentinel = object()
    _stub_atomic_and_super(monkeypatch, super_calls, sentinel)

    view = OrgaCRUDView()
    view.request = SimpleNamespace()
    form = SimpleNamespace(instance=SimpleNamespace(event="unchanged"))

    result = view.form_valid(form)

    assert form.instance.event == "unchanged"
    assert result is sentinel
    assert super_calls == [(form, {})]
