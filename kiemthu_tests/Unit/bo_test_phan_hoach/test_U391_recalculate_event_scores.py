# U391 (recalculate_event_scores) — Bộ test Phân hoạch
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


@pytest.mark.django_db
def test_U391_BB_01(mocker):
    event = EventFactory()
    s1, s2 = SubmissionFactory(event=event), SubmissionFactory(event=event)
    reviews = [ReviewFactory(submission=s1), ReviewFactory(submission=s1), ReviewFactory(submission=s2)]
    other = ReviewFactory()
    spy = mocker.patch.object(review_domain, "update_review_score")
    recalculate_event_scores(event)
    assert spy.call_count == 3
    assert {c.args[0].pk for c in spy.call_args_list} == {r.pk for r in reviews}
    assert other.pk not in {c.args[0].pk for c in spy.call_args_list}
