# U147 (get_option_count_help_text) — Bộ test Biên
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


@pytest.mark.parametrize('text, min_number, max_number, expected', [('', 2, 2, 'Please select exactly 2 options.')], ids=['U147-BB-05'])
def test_get_option_count_help_text(text, min_number, max_number, expected):
    assert get_option_count_help_text(text, min_number, max_number) == expected
