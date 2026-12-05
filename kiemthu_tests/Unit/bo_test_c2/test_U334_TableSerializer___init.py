# U334 (TableSerializer.__init__) — Bộ test Hộp trắng (C2)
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
