"""V2-062 (apply_plugin_changes) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: event.plugin_list, modules (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-062 (apply_plugin_changes) — Bộ test Phân hoạch (Equivalence Partitioning)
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


def test_v2_062_bb_01_no_changes_returns_early(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    assert apply_plugin_changes(event, ["p1"]) is None
    p1.app.installed.assert_not_called()
    p1.app.uninstalled.assert_not_called()
    event.save.assert_not_called()


def test_v2_062_bb_02_install_plugin_with_hook(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event([])

    apply_plugin_changes(event, ["p1"])

    p1.app.installed.assert_called_once_with(event)
    assert event.plugins == "p1"
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_03_install_plugin_without_hook(monkeypatch):
    p_no_hook = _make_plugin("p_no_hook", with_installed=False, with_uninstalled=False)
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p_no_hook])
    event = _make_event([])

    apply_plugin_changes(event, ["p_no_hook"])

    assert event.plugins == "p_no_hook"
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_04_uninstall_plugin_with_hook(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_05_uninstall_unavailable_legacy_plugin(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["legacy"])

    apply_plugin_changes(event, [])

    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_06_unknown_module_ignored(monkeypatch):
    p1 = _make_plugin("p1")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1])
    event = _make_event(["p1"])

    apply_plugin_changes(event, ["p1", "unknown"])

    event.save.assert_not_called()
