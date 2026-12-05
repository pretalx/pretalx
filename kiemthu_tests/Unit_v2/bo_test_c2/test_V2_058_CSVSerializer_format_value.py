# U135 (CSVSerializer.format_value) — Bộ test Hộp trắng (C2)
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
