# U391 (recalculate_event_scores) — Bộ test Biên & Cận biên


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
def test_U391_BB_02(mocker):
    spy = mocker.patch.object(review_domain, "update_review_score")
    recalculate_event_scores(EventFactory())
    spy.assert_not_called()


@pytest.mark.django_db
def test_U391_BB_03():
    event = EventFactory()
    category = event.score_categories.first()
    category.weight = 1
    category.save()
    review = ReviewFactory(submission=SubmissionFactory(event=event))
    review.scores.set([ReviewScoreFactory(category=category, value=2), ReviewScoreFactory(category=category, value=3)])
    review.score = 0
    review.save()
    recalculate_event_scores(event)
    review.refresh_from_db()
    assert review.score == 5
