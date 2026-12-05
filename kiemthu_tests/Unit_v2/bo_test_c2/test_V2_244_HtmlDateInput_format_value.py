# V2-244 (HtmlDateInput.format_value) — Bộ test Hộp trắng (C2)
import datetime as dt
from types import SimpleNamespace
import pytest
from pretalx.common.forms.widgets import HtmlDateInput

pytestmark = pytest.mark.unit


def test_v2_244_c2_branch_true_date_and_datetime():
    """Phủ nhánh 1: L526→L527 (Đúng: value là dt.date hoặc dt.datetime)."""
    assert HtmlDateInput.format_value(SimpleNamespace(), dt.date(2026, 1, 2)) == "2026-01-02"
    assert (
        HtmlDateInput.format_value(SimpleNamespace(), dt.datetime(2026, 1, 2, 8, 5, 0))
        == "2026-01-02"
    )


def test_v2_244_c2_branch_false_falsy_or_non_date():
    """Phủ nhánh 2: L526→L528 (Sai: value falsy hoặc không phải date/datetime)."""
    assert HtmlDateInput.format_value(SimpleNamespace(), None) is None
    assert HtmlDateInput.format_value(SimpleNamespace(), "2026-01-02") == "2026-01-02"
