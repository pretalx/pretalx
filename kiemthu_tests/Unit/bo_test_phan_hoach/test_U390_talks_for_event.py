# U390 (talks_for_event) — Bộ test Phân hoạch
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
def test_U390_BB_01(event):
    [s1] = make_published_schedule(event, 1)
    SubmissionFactory(event=event, state="confirmed")
    event.refresh_from_db()
    assert list(talks_for_event(event)) == [s1]


@pytest.mark.django_db
def test_U390_BB_02(event):
    SubmissionFactory(event=event)
    assert list(talks_for_event(event)) == []
