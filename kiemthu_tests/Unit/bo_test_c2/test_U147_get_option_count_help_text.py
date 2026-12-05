# U147 (get_option_count_help_text) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("text", "min_number", "max_number", "expected"),
    (
        ("Base help", None, None, "Base help"),
        ("Base help", 0, 0, "Base help"),
        ("Base help", 2, 2, "Base help Please select exactly 2 options."),
        ("", 2, 2, "Please select exactly 2 options."),
        ("Base help", 1, 3, "Base help Please select between 1 and 3 options."),
        ("", 2, None, "Please select at least 2 options."),
        ("", None, 4, "Please select at most 4 options."),
    ),
)
def test_get_option_count_help_text_branches(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected
