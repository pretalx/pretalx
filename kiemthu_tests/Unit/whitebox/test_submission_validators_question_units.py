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


@pytest.mark.parametrize(
    ("value", "min_number", "max_number"),
    (
        (["a", "b"], 1, 3),
        (["a", "a"], None, 1),
        ([], None, None),
        (None, 0, 0),
    ),
)
def test_validate_option_count_valid(value, min_number, max_number):
    validate_option_count(value, min_number, max_number)


@pytest.mark.parametrize(
    ("value", "min_number", "max_number", "expected_count"),
    (
        (None, 1, None, "You selected 0 options."),
        (["a"], 2, 3, "You selected 1 options."),
        (["a", "b", "c"], None, 2, "You selected 3 options."),
    ),
)
def test_validate_option_count_raises_on_violation(
    value, min_number, max_number, expected_count
):
    with pytest.raises(ValidationError) as exc_info:
        validate_option_count(value, min_number, max_number)

    assert expected_count in str(exc_info.value)
