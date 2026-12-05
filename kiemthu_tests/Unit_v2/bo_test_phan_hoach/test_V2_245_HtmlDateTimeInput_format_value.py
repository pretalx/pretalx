# V2-245 (HtmlDateTimeInput.format_value) — Bộ test Phân hoạch
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateTimeInput

pytestmark = pytest.mark.unit


def test_v2_245_bb_01_datetime_value():
    assert (
        HtmlDateTimeInput.format_value(
            SimpleNamespace(), dt.datetime(2025, 5, 9, 14, 5, 30)
        )
        == "2025-05-09T14:05"
    )


def test_v2_245_bb_02_date_only_not_formatted():
    val = dt.date(2025, 5, 9)
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), val) == val


def test_v2_245_bb_03_string_value():
    assert (
        HtmlDateTimeInput.format_value(SimpleNamespace(), "2025-05-09T14:05")
        == "2025-05-09T14:05"
    )


def test_v2_245_bb_04_none_value():
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), None) is None


def test_v2_245_bb_05_empty_string_value():
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), "") == ""
