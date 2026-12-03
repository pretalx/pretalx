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


def test_table_serializer_init_merges_defaults_and_options():
    event = _event()
    default_ser = export.CSVSerializer(event)
    assert default_ser.event is event
    assert default_ser.options["delimiter"] == ","

    custom_ser = export.CSVSerializer(event, options={"delimiter": ";"})
    assert custom_ser.options["delimiter"] == ";"


def test_csv_serializer_format_value_branches():
    ser = export.CSVSerializer(_event(), options={"list_delimiter": "comma"})
    aware_dt = dt.datetime(2025, 6, 1, 10, 30, tzinfo=dt.timezone.utc)
    naive_dt = dt.datetime(2025, 6, 1, 10, 30)

    assert ser.format_value(None) == ""
    assert ser.format_value(True) == "Yes"
    assert ser.format_value(False) == "No"
    assert ser.format_value(["a", True, None]) == "a, Yes, "
    assert ser.format_value(aware_dt) == timezone.localtime(aware_dt).isoformat()
    assert ser.format_value(naive_dt) == "2025-06-01T10:30:00"
    assert ser.format_value(dt.date(2025, 6, 1)) == "2025-06-01"
    assert ser.format_value(dt.time(10, 30)) == "10:30:00"
    assert ser.format_value(42) == "42"


def test_xlsx_serializer_format_value_branches():
    ser = export.XLSXSerializer(_event(), options={"list_delimiter": "comma"})
    aware_dt = dt.datetime(2025, 6, 1, 10, 30, tzinfo=dt.timezone.utc)
    old_date = dt.date(1899, 12, 31)
    modern_date = dt.date(2025, 6, 1)
    time_val = dt.time(9, 15)

    assert ser.format_value([True, False, None, "x"]) == "Yes, No, , x"
    assert ser.format_value(aware_dt) == timezone.localtime(aware_dt)
    assert ser.format_value(old_date) == "1899-12-31"
    assert ser.format_value(modern_date) == modern_date
    assert ser.format_value(time_val) == time_val
    assert ser.format_value(None) is None
    assert ser.format_value(True) is True
    assert ser.format_value(Decimal("3.14")) == Decimal("3.14")
    assert ser.format_value("plain") == "plain"


def test_xlsx_serializer_render_all_cell_types_and_url_fallback(monkeypatch):
    ser = export.XLSXSerializer(_event())
    out = io.BytesIO()
    long_text = "x" * 100
    table = SimpleNamespace(
        export_name="Submissions",
        as_values=lambda: iter(
            [
                ["A", "URL", "Flag", "DT", "D", "T", "Num", "Wide"],
                [
                    None,
                    "https://example.com/ok",
                    True,
                    dt.datetime(2025, 6, 1, 12, 0),
                    dt.date(2025, 6, 1),
                    dt.time(12, 0),
                    123,
                    "line1\nline2",
                ],
                [
                    "s",
                    "https://example.com/fail",
                    False,
                    None,
                    None,
                    None,
                    Decimal("4.5"),
                    long_text,
                ],
            ]
        ),
    )

    orig_add_worksheet = xlsxwriter.Workbook.add_worksheet

    def patched_add_worksheet(self, name=None):
        ws = orig_add_worksheet(self, name)
        orig_write_url = ws.write_url

        def fake_write_url(row, col, url, *args, **kwargs):
            if url.endswith("/fail"):
                return -1
            return orig_write_url(row, col, url, *args, **kwargs)

        ws.write_url = fake_write_url
        return ws

    monkeypatch.setattr(xlsxwriter.Workbook, "add_worksheet", patched_add_worksheet)

    ser.render(table, out)

    assert out.getvalue()[:2] == b"PK"


def test_xlsx_serializer_render_empty_rows():
    ser = export.XLSXSerializer(_event())
    out = io.BytesIO()
    table = SimpleNamespace(
        export_name="",
        as_values=lambda: iter([["H"]]),
    )

    ser.render(table, out)

    assert out.getvalue()[:2] == b"PK"


def test_filters_to_querydict():
    empty = export.filters_to_querydict(None)
    assert dict(empty) == {}

    qd = export.filters_to_querydict({"state": ["accepted", "confirmed"], "q": 123})
    assert qd.getlist("state") == ["accepted", "confirmed"]
    assert qd["q"] == "123"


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
