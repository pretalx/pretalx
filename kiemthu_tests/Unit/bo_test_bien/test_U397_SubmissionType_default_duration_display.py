# U397 (SubmissionType.default_duration_display) — Bộ test Biên & Cận biên


import pytest


from pretalx.submission.models import SubmissionType


from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.parametrize('duration, expected', [(0, ''), (60, 'Default duration: 1\xa0hour'), (1, 'Default duration: 1\xa0minute')], ids=['U397-BB-03', 'U397-BB-04', 'U397-BB-05'])
def test_default_duration_display(duration, expected):
    assert SubmissionType(default_duration=duration).default_duration_display == expected


def test_U397_BB_06():
    assert SubmissionType(default_duration=59).default_duration_display == "Default duration: 59\xa0minutes"
    assert SubmissionType(default_duration=61).default_duration_display == "Default duration: 1\xa0hour, 1\xa0minute"
