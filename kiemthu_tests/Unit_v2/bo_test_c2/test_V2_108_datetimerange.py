# U158 (datetimerange) — Bộ test Hộp trắng (C2)
from datetime import UTC, datetime
import pytest
from pretalx.common.templatetags.datetimerange import datetimerange


pytestmark = pytest.mark.unit


def test_datetimerange_returns_empty_when_both_missing():
    assert datetimerange(None, None) == ""


def test_datetimerange_renders_single_time_when_end_missing():
    start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC)

    result = datetimerange(start, None)

    assert result.startswith("<time ")
    assert 'class="timerange-block"' not in result


def test_datetimerange_same_day_uses_en_dash_without_spaces():
    start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC)
    end = datetime(2025, 5, 1, 12, 30, tzinfo=UTC)

    result = datetimerange(start, end)

    assert '<span class="timerange-block">' in result
    assert "</time>–<time " in result


@pytest.mark.parametrize(
    "end",
    (
        datetime(2025, 5, 2, 12, 0, tzinfo=UTC),
        datetime(2025, 6, 1, 12, 0, tzinfo=UTC),
        datetime(2026, 5, 1, 12, 0, tzinfo=UTC),
    ),
)
def test_datetimerange_different_day_uses_spaced_en_dash(end):
    start = datetime(2025, 5, 1, 10, 0, tzinfo=UTC)

    result = datetimerange(start, end)

    assert '<span class="timerange-block">' in result
    assert "</time> – <time " in result
