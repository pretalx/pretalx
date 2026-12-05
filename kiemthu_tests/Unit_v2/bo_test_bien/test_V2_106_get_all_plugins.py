"""V2-106 (get_all_plugins) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `apps.get_app_configs()` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-106 (get_all_plugins) — Bộ test Hộp đen: Giá trị biên & Cận biên
from types import SimpleNamespace
import pytest
from pretalx.common import plugins as mod


pytestmark = pytest.mark.unit


def _make_plugin_app(name, plugin_name):
    return SimpleNamespace(name=name, PretalxPluginMeta=SimpleNamespace(name=plugin_name))


def test_V2_106_BVA_01_zero_apps(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [])
    assert mod.get_all_plugins() == []


def test_V2_106_BVA_02_one_app(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    a1 = _make_plugin_app("pkg.a", "pretalx Alpha")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [a1])
    assert mod.get_all_plugins() == [a1.PretalxPluginMeta]


def test_V2_106_BVA_03_two_apps_sorted_by_name(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    a_beta = _make_plugin_app("pkg.b", "Beta")
    a_alpha = _make_plugin_app("pkg.a", "pretalx Alpha")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [a_beta, a_alpha])
    result = mod.get_all_plugins()
    assert [m.name for m in result] == ["pretalx Alpha", "Beta"]
