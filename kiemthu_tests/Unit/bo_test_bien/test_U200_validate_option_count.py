# U200 (validate_option_count) — Bộ test Biên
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
