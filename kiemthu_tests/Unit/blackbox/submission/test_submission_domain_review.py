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

T = dt.datetime(2026, 5, 10, 12, 0, tzinfo=dt.UTC)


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


@pytest.fixture
def phase_event(db):
    event = EventFactory()
    event.review_phases.all().delete()
    return event


def _phase(event, start=None, end=None, active=False):
    return ReviewPhaseFactory(event=event, start=start, end=end, is_active=active)


def _active(event):
    return list(event.review_phases.filter(is_active=True))


@pytest.mark.parametrize(
    "end_delta",
    [dt.timedelta(days=10), dt.timedelta(0), dt.timedelta(seconds=1)],
    ids=["U194-BB-01", "U194-BB-06", "U194-BB-09"],
)
def test_update_review_phase_keeps_active(phase_event, end_delta):
    a = _phase(phase_event, start=T - dt.timedelta(days=9), end=T + end_delta, active=True)
    with freeze_time(T):
        assert update_review_phase(phase_event) == a
    assert _active(phase_event) == [a]


@pytest.mark.parametrize(
    "start, end",
    [
        (None, None),
        (T, None),
        (T - dt.timedelta(seconds=1), T + dt.timedelta(days=1)),
    ],
    ids=["U194-BB-02", "U194-BB-07", "U194-BB-11"],
)
def test_update_review_phase_activates(phase_event, start, end):
    b = _phase(phase_event, start=start, end=end)
    with freeze_time(T):
        assert update_review_phase(phase_event) == b
    b.refresh_from_db()
    assert b.is_active is True


@pytest.mark.parametrize(
    "start, end",
    [
        (T + dt.timedelta(days=1), None),
        (T - dt.timedelta(days=2), T - dt.timedelta(days=1)),
        (T + dt.timedelta(seconds=1), None),
    ],
    ids=["U194-BB-04", "U194-BB-05", "U194-BB-10"],
)
def test_update_review_phase_none(phase_event, start, end):
    b = _phase(phase_event, start=start, end=end)
    with freeze_time(T):
        assert update_review_phase(phase_event) is None
    b.refresh_from_db()
    assert b.is_active is False


def test_U194_BB_03(phase_event):
    a = _phase(phase_event, start=T - dt.timedelta(days=5), end=T - dt.timedelta(days=1), active=True)
    with freeze_time(T):
        assert update_review_phase(phase_event) is None
    a.refresh_from_db()
    assert a.is_active is False


def test_U194_BB_08(phase_event):
    a = _phase(phase_event, start=T - dt.timedelta(days=5), end=T - dt.timedelta(seconds=1), active=True)
    b = _phase(phase_event, start=T, end=None)
    with freeze_time(T):
        assert update_review_phase(phase_event) == b
    a.refresh_from_db()
    b.refresh_from_db()
    assert a.is_active is False and b.is_active is True
    assert b.logged_actions().filter(action_type__endswith=".activate").exists()
