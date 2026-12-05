# U134 (EventPluginSignal.send) — Bộ test Biên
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
