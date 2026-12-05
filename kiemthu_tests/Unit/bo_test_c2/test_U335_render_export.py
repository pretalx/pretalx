# U335 (render_export) — Bộ test Hộp trắng (C2)
import datetime as dt
import io
from decimal import Decimal
from types import SimpleNamespace
import pytest
import xlsxwriter
from django.utils import timezone
from pretalx.common.tables import export


pytestmark = pytest.mark.unit

def _event(tz=dt.timezone.utc):
    return SimpleNamespace(
        locales=["en"],
        named_locales=[("en", "English")],
        locale="en",
        tz=tz,
    )


def test_render_export_unknown_format_raises(monkeypatch):
    monkeypatch.setattr(export, "get_table_serializer", lambda event, fmt: None)

    with pytest.raises(export.ExportError, match="unknown format"):
        export.render_export(_event(), SimpleNamespace(), {"serializer": "bad"}, io.BytesIO())


def test_render_export_success(monkeypatch):
    calls = []

    class _DummySerializer:
        def __init__(self, event, options=None):
            calls.append(("init", event, options))

        def export(self, table, file):
            calls.append(("export", table, file, timezone.get_current_timezone()))

    tz = dt.timezone(dt.timedelta(hours=3))
    event = _event(tz=tz)
    user = SimpleNamespace()
    fake_table = SimpleNamespace(name="tbl")
    out = io.BytesIO()

    monkeypatch.setattr(
        export, "get_table_serializer", lambda ev, fmt: _DummySerializer
    )
    monkeypatch.setattr(
        export,
        "build_export_table",
        lambda ev, usr, cfg: calls.append(("build", timezone.get_current_timezone()))
        or fake_table,
    )

    export.render_export(
        event,
        user,
        {"serializer": "dummy", "serializer_options": {"delimiter": ";"}},
        out,
    )

    assert calls == [
        ("init", event, {"delimiter": ";"}),
        ("build", tz),
        ("export", fake_table, out, tz),
    ]
