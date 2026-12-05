"""V2-106 (get_all_plugins) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `apps.get_app_configs()`, `event`, `settings.HIGHLIGHTED_PLUGINS` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-106 (get_all_plugins) — Bộ test Hộp đen: Phân hoạch
from types import SimpleNamespace
import pytest
from pretalx.common import plugins as mod


pytestmark = pytest.mark.unit


def _make_plugin_app(name, plugin_name, is_available=None):
    meta = SimpleNamespace(name=plugin_name)
    attrs = {"name": name, "PretalxPluginMeta": meta}
    if is_available is not None:
        attrs["is_available"] = is_available
    return SimpleNamespace(**attrs)


def test_V2_106_BB_01_no_apps(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [])
    assert mod.get_all_plugins() == []


def test_V2_106_BB_02_app_without_plugin_meta(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    regular_app = SimpleNamespace(name="django.contrib.admin")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [regular_app])
    assert mod.get_all_plugins() == []


def test_V2_106_BB_03_highlighted_sorted_first_and_attributes_set(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = ["pkg.zeta"]
    app_alpha = _make_plugin_app("pkg.alpha", "Alpha")
    app_zeta = _make_plugin_app("pkg.zeta", "Zeta")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [app_alpha, app_zeta])

    result = mod.get_all_plugins(event=None)
    assert [m.name for m in result] == ["Zeta", "Alpha"]
    assert result[0].highlighted is True
    assert result[0].module == "pkg.zeta"
    assert result[0].app is app_zeta
    assert result[1].highlighted is False


def test_V2_106_BB_04_event_filters_unavailable_plugins(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    ev = SimpleNamespace(slug="conf")
    app_ok = _make_plugin_app("pkg.ok", "Ok", is_available=lambda e: e is ev)
    app_no = _make_plugin_app("pkg.no", "No", is_available=lambda e: False)
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [app_ok, app_no])

    result = mod.get_all_plugins(event=ev)
    assert result == [app_ok.PretalxPluginMeta]


def test_V2_106_BB_05_event_none_does_not_call_is_available(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    called = []
    app_p = _make_plugin_app(
        "pkg.p", "Plugin", is_available=lambda e: called.append(e) or False
    )
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [app_p])

    result = mod.get_all_plugins(event=None)
    assert result == [app_p.PretalxPluginMeta]
    assert called == []
