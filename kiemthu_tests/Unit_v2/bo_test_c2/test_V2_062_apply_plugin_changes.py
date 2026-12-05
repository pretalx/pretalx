# V2-062 (apply_plugin_changes) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.event.domain import plugins as plugins_mod
from pretalx.event.domain.plugins import apply_plugin_changes

pytestmark = pytest.mark.unit


def _make_plugin(module, *, with_installed=True, with_uninstalled=True):
    app = SimpleNamespace()
    if with_installed:
        app.installed = MagicMock()
    if with_uninstalled:
        app.uninstalled = MagicMock()
    return SimpleNamespace(module=module, app=app)


def _make_event(plugin_list):
    return SimpleNamespace(
        plugin_list=list(plugin_list),
        plugins=",".join(plugin_list),
        save=MagicMock(),
    )


def test_c2_target_equals_active_returns_early(monkeypatch):
    # L12->L13 (T)
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    apply_plugin_changes(event, ["p1"])
    event.save.assert_not_called()


def test_c2_install_two_plugins_with_and_without_hook_zero_uninstall(monkeypatch):
    # L12->L15 (F), L15 loop (2x) + exit, L16 (T & F), L18 (0x exit)
    p1 = _make_plugin("p1", with_installed=True)
    p2 = _make_plugin("p2", with_installed=False)
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1", "p2"])

    p1.app.installed.assert_called_once_with(event)
    assert set(event.plugins.split(",")) == {"p1", "p2"}
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_c2_uninstall_with_hook_without_hook_and_missing_zero_install(monkeypatch):
    # L12->L15 (F), L15 (0x exit), L18 loop (3x) + exit, L19 (T & F)
    p1 = _make_plugin("p1", with_uninstalled=True)
    p2 = _make_plugin("p2", with_uninstalled=False)
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event(["p1", "p2", "gone"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])
