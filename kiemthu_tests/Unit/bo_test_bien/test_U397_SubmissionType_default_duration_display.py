# U397 (SubmissionType.default_duration_display) — Bộ test Biên
import pytest
from pretalx.submission.models import SubmissionType
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.parametrize('duration, expected', [(0, ''), (60, 'Default duration: 1\xa0hour')], ids=['U397-BB-03', 'U397-BB-04'])
def test_default_duration_display(duration, expected):
    assert SubmissionType(default_duration=duration).default_duration_display == expected
