# U075 (log_initial) — Bộ test Hộp trắng (C2)
import os
from pathlib import Path
from types import SimpleNamespace
import pytest
from pretalx.common.text import console


pytestmark = pytest.mark.unit

def _patch_console_output(monkeypatch):
    calls = []
    monkeypatch.setattr(
        console,
        "start_box",
        lambda size: calls.append(("start", size)),
    )
    monkeypatch.setattr(
        console,
        "print_line",
        lambda text, box=False, bold=False, size=None: calls.append(
            ("line", text, box, bold, size)
        ),
    )
    monkeypatch.setattr(
        console,
        "end_box",
        lambda size: calls.append(("end", size)),
    )
    return calls


def test_log_initial_skips_when_config_files_missing(monkeypatch):
    calls = _patch_console_output(monkeypatch)
    monkeypatch.setattr(os, "geteuid", lambda: 0, raising=False)
    monkeypatch.setattr(
        console,
        "settings",
        SimpleNamespace(CONFIG_FILES=[]),
    )

    console.log_initial()

    assert calls == [("line", "You are running pretalx as root, why?", False, True, None)]


def test_log_initial_with_plugins_and_debug_and_non_root(monkeypatch):
    calls = _patch_console_output(monkeypatch)
    monkeypatch.setattr(os, "geteuid", lambda: 1000, raising=False)
    monkeypatch.setattr(
        console,
        "settings",
        SimpleNamespace(
            CONFIG_FILES=[Path("/etc/pretalx/pretalx.cfg")],
            DATABASES={
                "default": {
                    "ENGINE": "django.db.backends.postgresql",
                    "NAME": "pretalx_db",
                }
            },
            LOG_DIR="/var/log/pretalx",
            PLUGINS=[
                "pretalx_plugin_alpha_very_long_name_one",
                "pretalx_plugin_beta_very_long_name_two",
                "pretalx_plugin_gamma_very_long_name_three",
            ],
            DEBUG=True,
        ),
    )

    console.log_initial()

    assert calls[0][0] == "start"
    assert calls[-1][0] == "end"
    line_texts = [entry[1] for entry in calls if entry[0] == "line"]
    assert any("pretalx v" in text for text in line_texts)
    assert any("Plugins:" in text for text in line_texts)
    assert any("DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!" in text for text in line_texts)
    assert not any("root" in text for text in line_texts)
