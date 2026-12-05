# U194 (update_review_phase) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('end_delta', [dt.timedelta(0), dt.timedelta(seconds=1)], ids=['U194-BB-06', 'U194-BB-09'])
def test_update_review_phase_keeps_active(phase_event, end_delta):
    a = _phase(phase_event, start=T - dt.timedelta(days=9), end=T + end_delta, active=True)
    with freeze_time(T):
        assert update_review_phase(phase_event) == a
    assert _active(phase_event) == [a]


@pytest.mark.parametrize('start, end', [(T, None), (T - dt.timedelta(seconds=1), T + dt.timedelta(days=1))], ids=['U194-BB-07', 'U194-BB-11'])
def test_update_review_phase_activates(phase_event, start, end):
    b = _phase(phase_event, start=start, end=end)
    with freeze_time(T):
        assert update_review_phase(phase_event) == b
    b.refresh_from_db()
    assert b.is_active is True


@pytest.mark.parametrize('start, end', [(T + dt.timedelta(seconds=1), None)], ids=['U194-BB-10'])
def test_update_review_phase_none(phase_event, start, end):
    b = _phase(phase_event, start=start, end=end)
    with freeze_time(T):
        assert update_review_phase(phase_event) is None
    b.refresh_from_db()
    assert b.is_active is False


def test_U194_BB_08(phase_event):
    a = _phase(phase_event, start=T - dt.timedelta(days=5), end=T - dt.timedelta(seconds=1), active=True)
    b = _phase(phase_event, start=T, end=None)
    with freeze_time(T):
        assert update_review_phase(phase_event) == b
    a.refresh_from_db()
    b.refresh_from_db()
    assert a.is_active is False and b.is_active is True
    assert b.logged_actions().filter(action_type__endswith=".activate").exists()
