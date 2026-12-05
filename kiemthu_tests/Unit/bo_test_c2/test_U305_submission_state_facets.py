# U305 (submission_state_facets) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.models import Q
from pretalx.submission.domain.queries import submission as submission_queries


pytestmark = pytest.mark.unit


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
