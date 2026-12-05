"""V2-057 (EventPluginSignal.send_robust) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.receivers` & `sender_receivers_cache`, `sender`, `app_cache`, Trạng thái receiver (`_is_active` & kết quả) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-057 (EventPluginSignal.send_robust) — Bộ test Hộp đen: Phân hoạch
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


def _make_signal(receivers, cache=None, live=(), active_set=None):
    return SimpleNamespace(
        receivers=receivers,
        sender_receivers_cache=cache if cache is not None else {},
        get_live_receivers=lambda sender: list(live),
        _is_active=lambda sender, r: (active_set is None or r in active_set),
    )


def test_V2_057_BB_01_invalid_sender_raises():
    sig = _make_signal(receivers=[])
    with pytest.raises(ValueError, match="Sender needs to be an event."):
        EventPluginSignal.send_robust(sig, sender="not-an-event")


def test_V2_057_BB_02_no_receivers_returns_empty():
    sig = _make_signal(receivers=[])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []


def test_V2_057_BB_03_cached_no_receivers_returns_empty():
    ev = _make_event()
    sig = _make_signal(receivers=[object()], cache={ev: NO_RECEIVERS})
    assert EventPluginSignal.send_robust(sig, sender=ev) == []


def test_V2_057_BB_04_active_ok_active_error_inactive_and_populate_cache(monkeypatch):
    populated = []
    monkeypatch.setattr(signals_module, "app_cache", {})
    monkeypatch.setattr(signals_module, "_populate_app_cache", lambda: populated.append(True))

    def b_fn(signal, sender, **named):
        return f"ok:{named['x']}"

    def a_fn(signal, sender, **named):
        raise RuntimeError("boom")

    def c_fn(signal, sender, **named):
        return "ignored"

    ev = _make_event()
    sig = _make_signal(
        receivers=[b_fn, a_fn, c_fn],
        live=[b_fn, a_fn, c_fn],
        active_set={a_fn, b_fn},
    )
    res = EventPluginSignal.send_robust(sig, sender=ev, x=1)
    assert populated == [True]
    assert len(res) == 2
    assert res[0][0] is a_fn and isinstance(res[0][1], RuntimeError)
    assert res[1] == (b_fn, "ok:1")


def test_V2_057_BB_05_sender_none_with_populated_cache(monkeypatch):
    populated = []
    monkeypatch.setattr(signals_module, "app_cache", {"mod": "app"})
    monkeypatch.setattr(signals_module, "_populate_app_cache", lambda: populated.append(True))

    def r_fn(signal, sender, **named):
        return "res"

    sig = _make_signal(receivers=[r_fn], live=[r_fn])
    res = EventPluginSignal.send_robust(sig, sender=None)
    assert populated == []
    assert res == [(r_fn, "res")]
