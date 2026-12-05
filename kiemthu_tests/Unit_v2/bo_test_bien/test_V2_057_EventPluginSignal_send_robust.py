"""V2-057 (EventPluginSignal.send_robust) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.receivers` & `sender_receivers_cache` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-057 (EventPluginSignal.send_robust) — Bộ test Hộp đen: Biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common import signals as signals_module
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event

pytestmark = pytest.mark.unit


def _make_event(pk=1):
    ev = Event.__new__(Event)
    ev.pk = pk
    return ev


def _make_signal(live):
    return SimpleNamespace(
        receivers=[object()],
        sender_receivers_cache={},
        get_live_receivers=lambda sender: list(live),
        _is_active=lambda sender, r: True,
    )


def test_V2_057_BB_06_live_receivers_0(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})
    sig = _make_signal([])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == []


def test_V2_057_BB_07_live_receivers_1(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})

    def r1(signal, sender, **named):
        return "v1"

    sig = _make_signal([r1])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == [(r1, "v1")]


def test_V2_057_BB_08_live_receivers_2_sorted(monkeypatch):
    monkeypatch.setattr(signals_module, "app_cache", {"a": 1})

    def r_b(signal, sender, **named):
        return "vb"

    def r_a(signal, sender, **named):
        return "va"

    sig = _make_signal([r_b, r_a])
    assert EventPluginSignal.send_robust(sig, sender=_make_event()) == [
        (r_a, "va"),
        (r_b, "vb"),
    ]
