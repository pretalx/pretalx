# V2-106 (get_all_plugins) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import plugins as mod


pytestmark = pytest.mark.unit


def test_c2_zero_apps_loop_exit(settings, monkeypatch):
    # Phủ L32→L43 (thoát vòng lặp 0 lần)
    settings.HIGHLIGHTED_PLUGINS = []
    monkeypatch.setattr(mod.apps, "get_app_configs", lambda: [])
    assert mod.get_all_plugins() == []


def test_c2_all_branches_meta_and_availability(settings, monkeypatch):
    # Phủ L32→L33 (lặp nhiều lần), L33→L32 (Sai), L33→L34 (Đúng),
    # L39→L40 (Đúng: bị lọc bỏ), L39→L42 (Sai: giữ lại), L32→L43 (thoát sau lặp)
    settings.HIGHLIGHTED_PLUGINS = ["pkg.kept"]
    non_plugin = SimpleNamespace(name="pkg.plain")
    excluded = SimpleNamespace(
        name="pkg.excluded",
        PretalxPluginMeta=SimpleNamespace(name="Excluded"),
        is_available=lambda e: False,
    )
    kept = SimpleNamespace(
        name="pkg.kept",
        PretalxPluginMeta=SimpleNamespace(name="Kept"),
        is_available=lambda e: True,
    )
    no_hook = SimpleNamespace(
        name="pkg.nohook",
        PretalxPluginMeta=SimpleNamespace(name="NoHook"),
    )
    monkeypatch.setattr(
        mod.apps, "get_app_configs", lambda: [non_plugin, excluded, kept, no_hook]
    )

    result = mod.get_all_plugins(event=SimpleNamespace(slug="ev"))
    assert [m.name for m in result] == ["Kept", "NoHook"]
    assert result[0].highlighted is True
    assert result[1].highlighted is False
