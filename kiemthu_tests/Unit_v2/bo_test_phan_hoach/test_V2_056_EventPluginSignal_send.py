"""V2-056 (EventPluginSignal.send) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: _is_active từng receiver, sender, self.receivers / cache, app_cache (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# U134 (EventPluginSignal.send) — Bộ test Phân hoạch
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


def test_U134_BB_01(monkeypatch, mocker):
    monkeypatch.setattr(signals, "app_cache", {})
    populate = mocker.patch.object(signals, "_populate_app_cache")
    calls = []
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx_pages.signals.r2", "r2", calls=calls), weak=False)
    assert sig.send(sender=None) == []
    populate.assert_called_once()
    assert calls == []


def test_U134_BB_02():
    sig = EventPluginSignal()
    sig.connect(_recv("pretalx.common.x"), weak=False)
    with pytest.raises(ValueError, match="Sender needs to be an event."):
        sig.send(sender="abc")


def test_U134_BB_03():
    assert EventPluginSignal().send(sender=_event()) == []
