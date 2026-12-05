"""V2-056 (EventPluginSignal.send) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: _is_active từng receiver (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# U134 (EventPluginSignal.send) — Bộ test Biên & Cận biên


from types import SimpleNamespace as NS


import pytest


from pretalx.common import signals


from pretalx.common.signals import EventPluginSignal


from pretalx.event.models import Event


def _recv(module, name="recv", result=None, calls=None):
    def func(**kwargs):
        if calls is not None:
            calls.append(kwargs)
        return result

    func.__module__ = module
    func.__name__ = name
    return func


@pytest.fixture
def pages_cache(monkeypatch):
    monkeypatch.setitem(signals.app_cache, "pretalx_pages", NS(name="pretalx_pages"))


def _event(plugins=""):
    return Event(pk=999, slug="ev", plugins=plugins)


def test_U134_BB_04(pages_cache):
    calls = []
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx_pages.signals", calls=calls), weak=False)
    assert sig.send(sender=_event("")) == []
    assert calls == []


def test_U134_BB_05(pages_cache):
    calls = []
    r1 = _recv("pretalx.common", "r1", result="a", calls=calls)
    sig = EventPluginSignal()
    sig.connect(r1, weak=False)
    ev = _event()
    assert sig.send(sender=ev, foo=1) == [(r1, "a")]
    assert calls == [{"signal": sig, "sender": ev, "foo": 1}]


def test_U134_BB_06(pages_cache):
    # module "core" dùng tiền tố pretalx.common.* để thuộc CORE_MODULES
    rz, ra = _recv("pretalx.common.z"), _recv("pretalx.common.a")
    sig = EventPluginSignal()
    sig.connect(rz, weak=False)
    sig.connect(ra, weak=False)
    result = sig.send(sender=_event())
    assert [r[0] for r in result] == [ra, rz]
