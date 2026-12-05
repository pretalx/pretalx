# U200 (validate_option_count) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('value, min_number, max_number', [(['a', 'b', 'c'], 2, 4), (None, None, None)], ids=['U200-BB-01', 'U200-BB-02'])
def test_validate_option_count_ok(value, min_number, max_number):
    validate_option_count(value, min_number, max_number)


@pytest.mark.parametrize('value, min_number, max_number, message', [(['a', 'a', 'a'], 2, None, 'Please select at least 2 options. You selected 1 options.'), (['a', 'b', 'c'], None, 2, 'Please select at most 2 options. You selected 3 options.')], ids=['U200-BB-03', 'U200-BB-04'])
def test_validate_option_count_error(value, min_number, max_number, message):
    with pytest.raises(ValidationError) as exc:
        validate_option_count(value, min_number, max_number)
    assert exc.value.messages == [message]
