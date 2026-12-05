# U023 (XLSXSerializer.render) — Bộ test Hộp trắng (C2)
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
