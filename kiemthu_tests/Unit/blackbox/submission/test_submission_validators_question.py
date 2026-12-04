import pytest
from django.core.exceptions import ValidationError

from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
)


@pytest.mark.parametrize(
    "text, min_number, max_number, expected",
    [
        ("Pick", None, None, "Pick"),
        ("Pick", 2, 4, "Pick Please select between 2 and 4 options."),
        (None, 1, None, "Please select at least 1 options."),
        ("", 0, 4, "Please select at most 4 options."),
        ("", 2, 2, "Please select exactly 2 options."),
        ("Pick", 2, 3, "Pick Please select between 2 and 3 options."),
    ],
    ids=["U147-BB-01", "U147-BB-02", "U147-BB-03", "U147-BB-04", "U147-BB-05", "U147-BB-06"],
)
def test_get_option_count_help_text(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected


@pytest.mark.xfail(reason="NGHI LỖI: không kiểm tra min>max", strict=True)
def test_U147_BB_07():
    assert get_option_count_help_text("", 3, 2) != "Please select between 3 and 2 options."


@pytest.mark.parametrize(
    "value, min_number, max_number",
    [
        (["a", "b", "c"], 2, 4),
        (None, None, None),
        (["a", "b"], 2, 4),
        (["a", "b", "c", "d"], 2, 4),
    ],
    ids=["U200-BB-01", "U200-BB-02", "U200-BB-05", "U200-BB-06"],
)
def test_validate_option_count_ok(value, min_number, max_number):
    validate_option_count(value, min_number, max_number)


@pytest.mark.parametrize(
    "value, min_number, max_number, message",
    [
        (["a", "a", "a"], 2, None, "Please select at least 2 options. You selected 1 options."),
        (["a", "b", "c"], None, 2, "Please select at most 2 options. You selected 3 options."),
        (["a"], 2, 4, "Please select between 2 and 4 options. You selected 1 options."),
        (list("abcde"), 2, 4, "Please select between 2 and 4 options. You selected 5 options."),
    ],
    ids=["U200-BB-03", "U200-BB-04", "U200-BB-07", "U200-BB-08"],
)
def test_validate_option_count_error(value, min_number, max_number, message):
    with pytest.raises(ValidationError) as exc:
        validate_option_count(value, min_number, max_number)
    assert exc.value.messages == [message]
