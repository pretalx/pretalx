"""V2-057 (EventPluginSignal.send_robust) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): `self.receivers` & `sender_receivers_cache`
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): sender, self.receivers & sender_receivers_cache, app_cache, Trạng thái receiver (_is_active & kết quả), Trạng thái receiver (`_is_active` & kết quả)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from django.dispatch.dispatcher import NO_RECEIVERS
from pretalx.common import signals as signals_module
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_signal_bva(live):
    return SimpleNamespace(
        receivers=[object()],
        sender_receivers_cache={},
        get_live_receivers=lambda sender: list(live),
        _is_active=lambda sender, r: True,
    )

def test_V2_057_BB_06_live_receivers_0(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})
    sig = _make_signal_bva([])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []

def test_V2_057_BB_07_live_receivers_1(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})

    def r1(signal, sender, **named):
        return "v1"

    sig = _make_signal_bva([r1])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == [(r1, "v1")]

def test_V2_057_BB_08_live_receivers_2_sorted(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})

    def r_b(signal, sender, **named):
        return "vb"

    def r_a(signal, sender, **named):
        return "va"

    sig = _make_signal_bva([r_b, r_a])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == [
        (r_a, "va"),
        (r_b, "vb"),
    ]
