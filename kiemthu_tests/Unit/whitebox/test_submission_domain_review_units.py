from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

from pretalx.submission.domain import review as review_domain

pytestmark = pytest.mark.unit


def test_recalculate_event_scores_updates_each_review(monkeypatch):
    updated = []
    monkeypatch.setattr(
        review_domain, "update_review_score", lambda r: updated.append(r)
    )
    r1 = SimpleNamespace(pk=1)
    r2 = SimpleNamespace(pk=2)

    class _Query:
        def __init__(self, items):
            self._items = items
            self.selected_related = None

        def select_related(self, *fields):
            self.selected_related = fields
            return self._items

    query = _Query([r1, r2])
    event = SimpleNamespace(reviews=query)

    review_domain.recalculate_event_scores(event)

    assert query.selected_related == ("submission__event", "submission__track")
    assert updated == [r1, r2]


def test_recalculate_event_scores_handles_empty_reviews(monkeypatch):
    updated = []
    monkeypatch.setattr(
        review_domain, "update_review_score", lambda r: updated.append(r)
    )
    event = SimpleNamespace(
        reviews=SimpleNamespace(select_related=lambda *fields: [])
    )

    review_domain.recalculate_event_scores(event)

    assert updated == []


def test_update_review_phase_keeps_active_phase_when_within_window(monkeypatch):
    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(review_domain, "now", lambda: anchor)
    active_phase = SimpleNamespace(
        start=anchor - timedelta(hours=1),
        end=anchor + timedelta(hours=1),
        is_active=True,
        save=lambda: pytest.fail("should not save active phase"),
    )
    event = SimpleNamespace(
        active_review_phase=active_phase,
        review_phases=SimpleNamespace(all=lambda: [active_phase]),
    )

    result = review_domain.update_review_phase(event)

    assert result is active_phase


def test_update_review_phase_deactivates_expired_phase_and_activates_next(monkeypatch):
    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(review_domain, "now", lambda: anchor)
    activated = []
    monkeypatch.setattr(
        review_domain, "activate_review_phase", lambda p: activated.append(p)
    )

    saved = []
    expired_phase = SimpleNamespace(
        start=anchor - timedelta(days=2),
        end=anchor - timedelta(days=1),
        is_active=True,
        save=lambda: saved.append(True),
    )
    next_phase = SimpleNamespace(
        start=None,
        end=None,
        is_active=False,
    )
    event = SimpleNamespace(
        active_review_phase=expired_phase,
        review_phases=SimpleNamespace(all=lambda: [expired_phase, next_phase]),
    )

    result = review_domain.update_review_phase(event)

    assert expired_phase.is_active is False
    assert saved == [True]
    assert activated == [next_phase]
    assert result is next_phase


def test_update_review_phase_returns_none_when_no_active_or_matching_phase(monkeypatch):
    anchor = datetime(2026, 6, 1, 12, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(review_domain, "now", lambda: anchor)
    future_phase = SimpleNamespace(
        start=anchor + timedelta(days=1),
        end=anchor + timedelta(days=2),
    )
    event = SimpleNamespace(
        active_review_phase=None,
        review_phases=SimpleNamespace(all=lambda: [future_phase]),
    )

    result = review_domain.update_review_phase(event)

    assert result is None
