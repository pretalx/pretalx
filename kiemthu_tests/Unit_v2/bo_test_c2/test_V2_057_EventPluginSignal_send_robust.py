# V2-057 (EventPluginSignal.send_robust) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.dispatch.dispatcher import NO_RECEIVERS
from pretalx.common import signals as signals_module
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event

pytestmark = pytest.mark.unit


def _make_event(pk=1):
    ev = Event.__new__(Event)
    ev.pk = pk
    return ev


def test_c2_invalid_sender_raises():
    # L101->L102 (True)
    sig = SimpleNamespace(receivers=[], sender_receivers_cache={})
    with pytest.raises(ValueError):
        EventPluginSignal.send_robust(sig, sender=123)


def test_c2_no_receivers_early_return():
    # L101->L104 (False), L105->L109 (True)
    ev = _make_event()
    sig = SimpleNamespace(receivers=[object()], sender_receivers_cache={ev: NO_RECEIVERS})
    assert EventPluginSignal.send_robust(sig, sender=ev) == []


def test_c2_empty_cache_and_zero_live_receivers(monkeypatch):
    # L101->L104 (F), L105->L111 (F), L111->L112 (True), L114->L122 (0 iter)
    called = []
    monkeypatch.setattr(signals_module, "app_cache", {})
    monkeypatch.setattr(signals_module, "_populate_app_cache", lambda: called.append(1))
    sig = SimpleNamespace(
        receivers=[object()],
        sender_receivers_cache={},
        get_live_receivers=lambda s: [],
        _is_active=lambda s, r: True,
    )
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []
    assert called == [1]


def test_c2_populated_cache_and_active_inactive_error_receivers(monkeypatch):
    # L111->L114 (False), L114->L115 (loop), L115->L114 (False: inactive),
    # L115->L116 (True: active normal & active raising Exception), L114->L122 (exit)
    monkeypatch.setattr(signals_module, "app_cache", {"x": "y"})

    def ok_r(signal, sender, **named):
        return 42

    def err_r(signal, sender, **named):
        raise ZeroDivisionError("err")

    def skip_r(signal, sender, **named):
        return "skip"

    sig = SimpleNamespace(
        receivers=[ok_r, err_r, skip_r],
        sender_receivers_cache={},
        get_live_receivers=lambda s: [ok_r, err_r, skip_r],
        _is_active=lambda s, r: r is not skip_r,
    )
    res = EventPluginSignal.send_robust(sig, sender=_make_event())
    assert len(res) == 2
    assert res[0][0] is err_r and isinstance(res[0][1], ZeroDivisionError)
    assert res[1] == (ok_r, 42)
