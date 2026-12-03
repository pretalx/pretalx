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


def test_is_active_returns_falsy_when_module_not_in_app_cache(monkeypatch):
    monkeypatch.setattr("django.conf.settings.CORE_MODULES", ["pretalx.agenda"])
    monkeypatch.setattr(common_signals, "app_cache", {})
    receiver = _make_receiver("unknown_plugin.signals", "unknown_recv")

    assert not EventPluginSignal._is_active(
        SimpleNamespace(plugin_list=["my_plugin"]), receiver
    )


def test_send_raises_value_error_for_non_event_sender():
    sig = EventPluginSignal()

    with pytest.raises(ValueError, match="Sender needs to be an event"):
        sig.send(sender=SimpleNamespace(slug="not-an-event"))


def test_send_returns_empty_when_no_receivers_or_no_receivers_cached():
    sig = EventPluginSignal()
    event = Event(pk=1, slug="conf")

    assert sig.send(sender=None) == []
    assert sig.send(sender=event) == []

    sig.receivers = [object()]
    sig.sender_receivers_cache[event] = NO_RECEIVERS
    assert sig.send(sender=event) == []


def test_send_populates_app_cache_filters_active_and_sorts_responses(monkeypatch):
    sig = EventPluginSignal()
    sig.receivers = [object()]
    event = Event(pk=1, slug="conf")
    populated = []

    def fake_populate():
        populated.append(True)
        common_signals.app_cache["fake"] = SimpleNamespace(name="fake")

    monkeypatch.setattr(common_signals, "app_cache", {})
    monkeypatch.setattr(common_signals, "_populate_app_cache", fake_populate)

    r_b = _make_receiver("pkg.b", "recv_b", return_value="b-res")
    r_a = _make_receiver("pkg.a", "recv_a", return_value="a-res")
    r_inactive = _make_receiver("pkg.c", "recv_c", return_value="c-res")

    monkeypatch.setattr(sig, "get_live_receivers", lambda sender: [r_b, r_inactive, r_a])
    monkeypatch.setattr(sig, "_is_active", lambda sender, recv: recv is not r_inactive)

    result = sig.send(sender=event, extra=123)

    assert populated == [True]
    assert result == [(r_a, "a-res"), (r_b, "b-res")]

    # Second send when app_cache is already populated does not repopulate
    sig.send(sender=event, extra=456)
    assert populated == [True]
