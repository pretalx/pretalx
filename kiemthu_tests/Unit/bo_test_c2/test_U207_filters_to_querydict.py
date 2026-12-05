# U207 (filters_to_querydict) — Bộ test Hộp trắng (C2)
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


def test_filters_to_querydict():
    empty = export.filters_to_querydict(None)
    assert dict(empty) == {}

    qd = export.filters_to_querydict({"state": ["accepted", "confirmed"], "q": 123})
    assert qd.getlist("state") == ["accepted", "confirmed"]
    assert qd["q"] == "123"
