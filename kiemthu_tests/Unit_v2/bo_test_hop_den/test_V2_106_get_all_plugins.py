"""V2-106 (get_all_plugins) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): apps.get_app_configs()
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): event, settings.HIGHLIGHTED_PLUGINS
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.common import plugins as mod

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_plugin_app_bva(name, plugin_name):
    return SimpleNamespace(name=name, PretalxPluginMeta=SimpleNamespace(name=plugin_name))

def test_V2_106_BVA_01_zero_apps(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [])
    assert mod.get_all_plugins() == []

def test_V2_106_BVA_02_one_app(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    a1 = _make_plugin_app_bva("pkg.a", "pretalx Alpha")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [a1])
    assert mod.get_all_plugins() == [a1.PretalxPluginMeta]

def test_V2_106_BVA_03_two_apps_sorted_by_name(settings, monkeypatch):
    settings.HIGHLIGHTED_PLUGINS = []
    a_beta = _make_plugin_app_bva("pkg.b", "Beta")
    a_alpha = _make_plugin_app_bva("pkg.a", "pretalx Alpha")
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [a_beta, a_alpha])
    result = mod.get_all_plugins()
    assert [m.name for m in result] == ["pretalx Alpha", "Beta"]
