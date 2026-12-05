# U305 (submission_state_facets) — Bộ test Phân hoạch
import pytest
from pretalx.submission.domain.queries.submission import (
    search_submissions,
    submission_state_facets,
    talks_for_event,
)
from tests.factories import SpeakerFactory, SubmissionFactory, UserFactory
from tests.utils import make_published_schedule
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.fixture
def facets_event(event):
    SubmissionFactory(event=event, state="submitted", pending_state="accepted")
    SubmissionFactory(event=event, state="submitted")
    SubmissionFactory(event=event, state="rejected")
    return event


@pytest.mark.django_db
@pytest.mark.parametrize('usable_states, expected', [(None, {'submitted': 2, 'rejected': 1, 'pending_state__accepted': 1})], ids=['U305-BB-01'])
def test_submission_state_facets(facets_event, usable_states, expected):
    assert submission_state_facets(facets_event, usable_states=usable_states) == expected


@pytest.mark.django_db
def test_U305_BB_02(event):
    SubmissionFactory(event=event, state="submitted")
    SubmissionFactory(event=event, state="submitted")
    SubmissionFactory(event=event, state="rejected")
    result = submission_state_facets(event, usable_states=["submitted", "rejected"])
    assert result == {"submitted": 2, "rejected": 1}
