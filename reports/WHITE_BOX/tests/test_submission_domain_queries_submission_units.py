from types import SimpleNamespace

import pytest
from django.db.models import Q

from pretalx.submission.domain.queries import submission as submission_queries

pytestmark = pytest.mark.unit


def test_search_submissions_returns_qs_when_query_empty():
    qs = object()

    assert submission_queries.search_submissions(qs, "", can_view_speakers=True) is qs


def test_search_submissions_uses_anonymised_search_when_cannot_view_speakers(
    monkeypatch,
):
    captured = {}

    def fake_anon(qs, query, fields):
        captured["args"] = (qs, query, list(fields))
        return "anon-result"

    monkeypatch.setattr(submission_queries, "_anonymised_search", fake_anon)
    qs = object()

    result = submission_queries.search_submissions(
        qs, "alice", can_view_speakers=False, fulltext=True
    )

    assert result == "anon-result"
    assert captured["args"] == (
        qs,
        "alice",
        [
            "code__icontains",
            "title__icontains",
            "description__icontains",
            "abstract__icontains",
            "notes__icontains",
            "internal_notes__icontains",
        ],
    )


def test_search_submissions_delegates_to_search_speakers_when_allowed(monkeypatch):
    captured = {}

    def fake_search_speakers(qs, query, *, prefix, include_email, or_q):
        captured["call"] = (qs, query, prefix, include_email, or_q)
        return "speaker-result"

    monkeypatch.setattr(submission_queries, "search_speakers", fake_search_speakers)
    qs = object()

    result = submission_queries.search_submissions(
        qs, "bob", can_view_speakers=True, fulltext=False
    )

    assert result == "speaker-result"
    got_qs, got_query, got_prefix, got_email, got_q = captured["call"]
    assert got_qs is qs
    assert got_query == "bob"
    assert got_prefix == "speakers__"
    assert got_email is False
    assert isinstance(got_q, Q)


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


def test_submission_state_facets_with_and_without_usable_states(monkeypatch):
    class _QS:
        def __init__(self, tag="all"):
            self.tag = tag
            self.filter_calls = []

        def all(self):
            return self

        def filter(self, **kwargs):
            self.filter_calls.append(kwargs)
            return _QS(f"{self.tag}:{kwargs}")

    qs = _QS()
    event = SimpleNamespace(submissions=qs)

    def fake_counts(target_qs, field):
        if field == "state":
            return {"submitted": 3} if "usable" in target_qs.tag else {"submitted": 5}
        return {"accepted": 2} if "usable" in target_qs.tag else {}

    monkeypatch.setattr(submission_queries, "submission_field_counts", fake_counts)

    # Without usable_states
    res_all = submission_queries.submission_state_facets(event)
    assert res_all == {"submitted": 5}

    # With usable_states
    class _UsableQS(_QS):
        def filter(self, **kwargs):
            if "state__in" in kwargs:
                return _UsableQS("usable")
            return _QS(f"{self.tag}:{kwargs}")

    event_usable = SimpleNamespace(submissions=_UsableQS())
    res_usable = submission_queries.submission_state_facets(
        event_usable, usable_states=["submitted"]
    )
    assert res_usable == {"submitted": 3, "pending_state__accepted": 2}
