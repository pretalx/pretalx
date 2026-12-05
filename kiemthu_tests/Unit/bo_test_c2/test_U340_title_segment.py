# U340 (title_segment) — Bộ test Hộp trắng (C2)
import pytest
from pretalx.common.templatetags.page_title import title_segment


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("value", "expected"),
    (
        ("  Schedule ::  ", "Schedule :: "),
        ("Talks", "Talks :: "),
        ("   ", ""),
        (" :: ", ""),
        ("", ""),
    ),
)
def test_title_segment(value, expected):
    assert title_segment(value) == expected
