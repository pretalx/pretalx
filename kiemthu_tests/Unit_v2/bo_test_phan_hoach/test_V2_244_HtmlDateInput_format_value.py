# V2-244 (HtmlDateInput.format_value) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateInput

pytestmark = pytest.mark.unit


def test_v2_244_bb_01_date_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), dt.date(2025, 5, 9)) == "2025-05-09"


def test_v2_244_bb_02_datetime_value():
    assert (
        HtmlDateInput.format_value(SimpleNamespace(), dt.datetime(2025, 5, 9, 14, 30, 0))
        == "2025-05-09"
    )


def test_v2_244_bb_03_string_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), "2025-05-09") == "2025-05-09"


def test_v2_244_bb_04_none_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), None) is None


def test_v2_244_bb_05_empty_string_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), "") == ""


def test_v2_244_bb_06_int_value():
    assert HtmlDateInput.format_value(SimpleNamespace(), 12345) == 12345
