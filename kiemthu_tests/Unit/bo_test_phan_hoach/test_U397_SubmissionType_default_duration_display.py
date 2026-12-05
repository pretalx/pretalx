# U397 (SubmissionType.default_duration_display) — Bộ test Phân hoạch
import pytest
from pretalx.submission.models import SubmissionType
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.parametrize('duration, expected', [(30, 'Default duration: 30\xa0minutes'), (None, '')], ids=['U397-BB-01', 'U397-BB-02'])
def test_default_duration_display(duration, expected):
    assert SubmissionType(default_duration=duration).default_duration_display == expected
