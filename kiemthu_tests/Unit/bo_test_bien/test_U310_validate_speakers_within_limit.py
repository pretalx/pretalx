# U310 (validate_speakers_within_limit) — Bộ test Biên
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.submission.validators.speaker import validate_speakers_within_limit
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


def _event(max_speakers):
    return SimpleNamespace(cfp=SimpleNamespace(max_speakers=max_speakers))


@pytest.mark.parametrize('max_speakers, current, pending, additional', [(3, 1, 1, 1), (None, 1, 0, 49)], ids=['U310-BB-05', 'U310-BB-06'])
def test_within_limit_ok(max_speakers, current, pending, additional):
    validate_speakers_within_limit(
        _event(max_speakers), current=current, pending=pending, additional=additional
    )
