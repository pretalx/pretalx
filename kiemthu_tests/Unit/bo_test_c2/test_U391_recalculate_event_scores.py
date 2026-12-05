# U391 (recalculate_event_scores) — Bộ test Hộp trắng (C2)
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
