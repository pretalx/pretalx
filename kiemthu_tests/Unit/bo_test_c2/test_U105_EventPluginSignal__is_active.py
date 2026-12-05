# U105 (EventPluginSignal._is_active) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.dispatch.dispatcher import NO_RECEIVERS
from pretalx.common import signals as common_signals
from pretalx.common.signals import EventPluginSignal
from pretalx.event.models import Event


pytestmark = pytest.mark.unit

def _make_receiver(module_name, name, return_value=None):
    def _fn(signal, sender, **named):
        return return_value

    _fn.__module__ = module_name
    _fn.__name__ = name
    return _fn


def test_is_active_returns_true_for_core_module(monkeypatch):
    monkeypatch.setattr("django.conf.settings.CORE_MODULES", ["pretalx.agenda"])
    receiver = _make_receiver("pretalx.agenda.signals", "core_recv")

    assert EventPluginSignal._is_active(None, receiver) is True


def test_is_active_returns_false_when_sender_has_no_plugins_or_is_none(monkeypatch):
    monkeypatch.setattr("django.conf.settings.CORE_MODULES", ["pretalx.agenda"])
    receiver = _make_receiver("thirdparty.plugin.signals", "ext_recv")

    assert EventPluginSignal._is_active(None, receiver) is False
    assert (
        EventPluginSignal._is_active(SimpleNamespace(plugin_list=[]), receiver)
        is False
    )


def test_is_active_resolves_plugin_from_app_cache_by_parent_module(monkeypatch):
    monkeypatch.setattr("django.conf.settings.CORE_MODULES", ["pretalx.agenda"])
    monkeypatch.setattr(
        common_signals,
        "app_cache",
        {"my_plugin": SimpleNamespace(name="my_plugin")},
    )
    receiver = _make_receiver("my_plugin.sub.signals", "plugin_recv")

    assert EventPluginSignal._is_active(
        SimpleNamespace(plugin_list=["my_plugin"]), receiver
    ) is True
    assert EventPluginSignal._is_active(
        SimpleNamespace(plugin_list=["other_plugin"]), receiver
    ) is False
