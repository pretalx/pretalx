# U194 (update_review_phase) — Bộ test Biên
import datetime as dt
import pytest
from django.utils import timezone
from freezegun import freeze_time
from pretalx.submission.domain import review as review_domain
from pretalx.submission.domain.review import recalculate_event_scores, update_review_phase
from tests.factories import (
    EventFactory,
    ReviewFactory,
    ReviewPhaseFactory,
    ReviewScoreFactory,
    SubmissionFactory,
)
from tests.factories import EventFactory


@pytest.fixture
def event(db):
    return EventFactory()


T = dt.datetime(2026, 5, 10, 12, 0, tzinfo=dt.UTC)

@pytest.fixture
def phase_event(db):
    event = EventFactory()
    event.review_phases.all().delete()
    return event

def _phase(event, start=None, end=None, active=False):
    return ReviewPhaseFactory(event=event, start=start, end=end, is_active=active)

def _active(event):
    return list(event.review_phases.filter(is_active=True))


@pytest.mark.parametrize('end_delta', [dt.timedelta(0)], ids=['U194-BB-06'])
def test_update_review_phase_keeps_active(phase_event, end_delta):
    a = _phase(phase_event, start=T - dt.timedelta(days=9), end=T + end_delta, active=True)
    with freeze_time(T):
        assert update_review_phase(phase_event) == a
    assert _active(phase_event) == [a]


@pytest.mark.parametrize('start, end', [(T, None)], ids=['U194-BB-07'])
def test_update_review_phase_activates(phase_event, start, end):
    b = _phase(phase_event, start=start, end=end)
    with freeze_time(T):
        assert update_review_phase(phase_event) == b
    b.refresh_from_db()
    assert b.is_active is True
