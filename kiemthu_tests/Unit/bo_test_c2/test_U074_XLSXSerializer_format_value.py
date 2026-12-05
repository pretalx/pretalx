# U074 (XLSXSerializer.format_value) — Bộ test Hộp trắng (C2)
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
