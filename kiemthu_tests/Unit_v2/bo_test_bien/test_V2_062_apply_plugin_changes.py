"""V2-062 (apply_plugin_changes) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: event.plugin_list, modules (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-062 (apply_plugin_changes) — Bộ test Giá trị biên & Cận biên (BVA)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.event.domain import plugins as plugins_mod
from pretalx.event.domain.plugins import apply_plugin_changes

pytestmark = pytest.mark.unit


def _make_plugin(module):
    app = SimpleNamespace(installed=MagicMock(), uninstalled=MagicMock())
    return SimpleNamespace(module=module, app=app)


def _make_event(plugin_list):
    return SimpleNamespace(
        plugin_list=list(plugin_list),
        plugins=",".join(plugin_list),
        save=MagicMock(),
    )


def test_v2_062_bb_07_empty_modules_and_empty_active(monkeypatch):
    p1, p2 = _make_plugin("p1"), _make_plugin("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, [])

    event.save.assert_not_called()


def test_v2_062_bb_08_install_single_plugin(monkeypatch):
    p1, p2 = _make_plugin("p1"), _make_plugin("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1"])

    p1.app.installed.assert_called_once_with(event)
    p2.app.installed.assert_not_called()
    assert event.plugins == "p1"
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_09_install_two_plugins(monkeypatch):
    p1, p2 = _make_plugin("p1"), _make_plugin("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1", "p2"])

    p1.app.installed.assert_called_once_with(event)
    p2.app.installed.assert_called_once_with(event)
    assert set(event.plugins.split(",")) == {"p1", "p2"}
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_10_uninstall_two_plugins(monkeypatch):
    p1, p2 = _make_plugin("p1"), _make_plugin("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event(["p1", "p2"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    p2.app.uninstalled.assert_called_once_with(event)
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])
