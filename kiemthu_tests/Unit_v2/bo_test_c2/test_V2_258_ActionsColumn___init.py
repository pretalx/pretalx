# V2-258 (ActionsColumn.__init__) — Bộ test Hộp trắng (C2)
import django_tables2 as tables
import pytest
from pretalx.common.tables.columns import ActionsColumn


pytestmark = pytest.mark.unit


def test_V2_258_c2_loop_zero_iterations(monkeypatch):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs

    monkeypatch.setattr(tables.Column, "__init__", fake_super_init)
    col = ActionsColumn(actions={})
    assert captured["kwargs"]["exclude_from_export"] is True
    assert col.orderable is False
    assert col.actions == {}


def test_V2_258_c2_loop_multiple_iterations(monkeypatch):
    captured = {}

    def fake_super_init(self, *args, **kwargs):
        captured["kwargs"] = kwargs

    monkeypatch.setattr(tables.Column, "__init__", fake_super_init)
    col = ActionsColumn(
        actions={
            "copy": {"color": "danger"},
            "custom": {"icon": "bolt", "url": "urls.bolt"},
        },
        exclude_from_export=False,
    )
    assert captured["kwargs"]["exclude_from_export"] is False
    assert col.orderable is False
    assert col.actions["copy"]["color"] == "danger"
    assert col.actions["copy"]["icon"] == "copy"
    assert col.actions["custom"] == {"icon": "bolt", "url": "urls.bolt"}
