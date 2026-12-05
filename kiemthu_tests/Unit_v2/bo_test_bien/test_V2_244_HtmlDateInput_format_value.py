# V2-244 (HtmlDateInput.format_value) — Bộ test Biên & Cận biên
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateInput

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (dt.date(2024, 2, 28), "2024-02-28"),
        (dt.date(2024, 2, 29), "2024-02-29"),
        (dt.date(2024, 3, 1), "2024-03-01"),
        (dt.date(2024, 12, 31), "2024-12-31"),
        (dt.date(2025, 1, 1), "2025-01-01"),
    ],
)
def test_v2_244_bva_date_boundaries(value, expected):
    assert HtmlDateInput.format_value(SimpleNamespace(), value) == expected
