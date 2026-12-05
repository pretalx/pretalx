# U200 (validate_option_count) — Bộ test Biên & Cận biên


import pytest


from django.core.exceptions import ValidationError


from pretalx.submission.validators.question import (
    get_option_count_help_text,
    validate_option_count,
)


from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.parametrize('value, min_number, max_number', [(['a', 'b'], 2, 4), (['a', 'b', 'c', 'd'], 2, 4)], ids=['U200-BB-05', 'U200-BB-06'])
def test_validate_option_count_ok(value, min_number, max_number):
    validate_option_count(value, min_number, max_number)


@pytest.mark.parametrize('value, min_number, max_number, message', [(['a'], 2, 4, 'Please select between 2 and 4 options. You selected 1 options.'), (list('abcde'), 2, 4, 'Please select between 2 and 4 options. You selected 5 options.')], ids=['U200-BB-07', 'U200-BB-08'])
def test_validate_option_count_error(value, min_number, max_number, message):
    with pytest.raises(ValidationError) as exc:
        validate_option_count(value, min_number, max_number)
    assert exc.value.messages == [message]
