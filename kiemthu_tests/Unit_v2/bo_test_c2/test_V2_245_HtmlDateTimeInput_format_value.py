# V2-245 (HtmlDateTimeInput.format_value) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateTimeInput

pytestmark = pytest.mark.unit


def test_v2_245_c2_branch_true_datetime():
    """Phủ nhánh 1: L548→L549 (Đúng: value là dt.datetime)."""
    assert (
        HtmlDateTimeInput.format_value(
            SimpleNamespace(), dt.datetime(2026, 3, 4, 9, 8, 7)
        )
        == "2026-03-04T09:08"
    )


def test_v2_245_c2_branch_false_falsy_or_non_datetime():
    """Phủ nhánh 2: L548→L550 (Sai: value là None, str hoặc dt.date)."""
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), None) is None
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), dt.date(2026, 3, 4)) == dt.date(2026, 3, 4)
    assert HtmlDateTimeInput.format_value(SimpleNamespace(), "2026-03-04T09:08") == "2026-03-04T09:08"
