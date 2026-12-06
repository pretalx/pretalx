"""V2-062 (apply_plugin_changes) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): event.plugin_list, modules
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.event.domain import plugins as plugins_mod
from pretalx.event.domain.plugins import apply_plugin_changes

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_plugin_bva(module):
    app = SimpleNamespace(installed=MagicMock(), uninstalled=MagicMock())
    return SimpleNamespace(module=module, app=app)

def test_v2_062_bb_07_empty_modules_and_empty_active(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, [])

    event.save.assert_not_called()

def test_v2_062_bb_08_install_single_plugin(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1"])

    p1.app.installed.assert_called_once_with(event)
    p2.app.installed.assert_not_called()
    assert event.plugins == "p1"
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_09_install_two_plugins(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event([])

    apply_plugin_changes(event, ["p1", "p2"])

    p1.app.installed.assert_called_once_with(event)
    p2.app.installed.assert_called_once_with(event)
    assert set(event.plugins.split(",")) == {"p1", "p2"}
    event.save.assert_called_once_with(update_fields=["plugins"])

def test_v2_062_bb_10_uninstall_two_plugins(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event(["p1", "p2"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    p2.app.uninstalled.assert_called_once_with(event)
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])


def test_v2_062_bb_11_uninstall_single_plugin(monkeypatch):
    p1, p2 = _make_plugin_bva("p1"), _make_plugin_bva("p2")
    monkeypatch.setattr(plugins_mod, "get_all_plugins", lambda event: [p1, p2])
    event = _make_event(["p1"])

    apply_plugin_changes(event, [])

    p1.app.uninstalled.assert_called_once_with(event)
    p2.app.uninstalled.assert_not_called()
    assert event.plugins == ""
    event.save.assert_called_once_with(update_fields=["plugins"])
