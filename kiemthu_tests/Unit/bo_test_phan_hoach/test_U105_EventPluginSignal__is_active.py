# U105 (EventPluginSignal._is_active) — Bộ test Phân hoạch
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


def test_U105_BB_01():
    assert EventPluginSignal._is_active(NS(plugin_list=["x"]), _recv("pretalx.orga.receivers")) is True


def test_U105_BB_02(pages_cache):
    ev = NS(plugin_list=["pretalx_pages"])
    assert EventPluginSignal._is_active(ev, _recv("pretalx_pages.signals.sub")) is True


def test_U105_BB_03():
    assert EventPluginSignal._is_active(None, _recv("pretalx_pages.signals")) is False


def test_U105_BB_04():
    assert EventPluginSignal._is_active(NS(plugin_list=[]), _recv("pretalx_pages.signals")) is False


def test_U105_BB_05(pages_cache):
    ev = NS(plugin_list=["other_plugin"])
    assert EventPluginSignal._is_active(ev, _recv("pretalx_pages.signals")) is False


def test_U105_BB_06():
    assert not EventPluginSignal._is_active(NS(plugin_list=["x"]), _recv("foo.bar"))
