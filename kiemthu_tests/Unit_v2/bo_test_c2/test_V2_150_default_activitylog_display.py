# V2-150 (default_activitylog_display) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common import log as log_mod

pytestmark = pytest.mark.unit


def _patch_tables(monkeypatch, templates=None, aliases=None, names=None):
    monkeypatch.setattr(log_mod, "TEMPLATE_LOG_NAMES", templates or {})
    monkeypatch.setattr(log_mod, "LOG_ALIASES", aliases or {})
    monkeypatch.setattr(log_mod, "LOG_NAMES", names or {})


def test_c2_template_found_and_data_matches(monkeypatch):
    # L475->L476 (Đúng), L479->L482 (Đúng)
    _patch_tables(monkeypatch, templates={"t.ok": "Hello {who}"})
    al = SimpleNamespace(action_type="t.ok", data={"who": "World"})
    assert log_mod.default_activitylog_display(None, al) == "Hello World"


def test_c2_template_found_but_data_invalid_or_missing_keys(monkeypatch):
    # L475->L476 (Đúng), L479->L483 (Sai)
    _patch_tables(
        monkeypatch,
        templates={"t.ok": "Hello {who}"},
        names={"t.ok": "Static fallback"},
    )
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="t.ok", data={})) == "Static fallback"
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="t.ok", data=["not-dict"])) == "Static fallback"


def test_c2_template_not_found_alias_and_missing(monkeypatch):
    # L475->L483 (Sai)
    _patch_tables(
        monkeypatch,
        aliases={"old": "new"},
        names={"new": "Mapped"},
    )
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="old", data=None)) == "Mapped"
    assert log_mod.default_activitylog_display(None, SimpleNamespace(action_type="missing", data=None)) is None
