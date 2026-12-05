# U200 (validate_option_count) — Bộ test Hộp trắng (C2)
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
)


pytestmark = pytest.mark.unit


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
