# U390 (talks_for_event) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.models import Q
from pretalx.submission.domain.queries import submission as submission_queries


pytestmark = pytest.mark.unit


def test_talks_for_event_with_schedule(monkeypatch):
    schedule = SimpleNamespace(pk=1)
    qs = SimpleNamespace(with_sorted_speakers=lambda: "sorted-talks")
    monkeypatch.setattr(
        submission_queries,
        "talks_for_schedule",
        lambda sched: qs if sched is schedule else None,
    )
    event = SimpleNamespace(
        current_schedule=schedule,
        submissions=SimpleNamespace(none=lambda: "empty"),
    )

    assert submission_queries.talks_for_event(event) == "sorted-talks"


def test_talks_for_event_without_schedule():
    event = SimpleNamespace(
        current_schedule=None,
        submissions=SimpleNamespace(none=lambda: "empty"),
    )

    assert submission_queries.talks_for_event(event) == "empty"
