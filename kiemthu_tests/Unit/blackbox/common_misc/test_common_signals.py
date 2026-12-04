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
