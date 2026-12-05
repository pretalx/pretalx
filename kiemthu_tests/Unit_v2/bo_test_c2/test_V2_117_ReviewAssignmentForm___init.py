# U166 (ReviewAssignmentForm.__init__) — Bộ test Hộp trắng (C2)
import io
from types import SimpleNamespace
import pytest
from django import forms
from pretalx.orga.forms import review as review_forms


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, items=None):
        self._items = list(items or [])
        self.ordered_by = None
        self.prefetched = []
        self.selected = []

    def order_by(self, field):
        self.ordered_by = field
        return self

    def prefetch_related(self, *fields):
        self.prefetched.extend(fields)
        return self

    def select_related(self, *fields):
        self.selected.extend(fields)
        return self

    def exists(self):
        return bool(self._items)

    def all(self):
        return list(self._items)

    def __iter__(self):
        return iter(self._items)


def test_review_assignment_form_init_uses_event_defaults_and_groups_teams(monkeypatch):
    reviewer_a = "Alice"
    reviewer_b = "Bob"
    track = "Security"
    team_limited = SimpleNamespace(
        limit_tracks=_DummyQuerySet([track]),
        members=_DummyQuerySet([reviewer_a]),
    )
    team_unlimited = SimpleNamespace(
        limit_tracks=_DummyQuerySet([]),
        members=_DummyQuerySet([reviewer_b]),
    )
    event = SimpleNamespace(
        reviewers=_DummyQuerySet([reviewer_a, reviewer_b]),
        submissions=_DummyQuerySet([SimpleNamespace(title="Talk 1")]),
    )
    monkeypatch.setattr(
        review_forms,
        "event_reviewer_teams",
        lambda ev: _DummyQuerySet([team_limited, team_unlimited]),
    )

    form = review_forms.ReviewAssignmentForm(event=event)

    assert form.review_mapping == {}
    assert form.reviewers.ordered_by == "name"
    assert form.submissions.ordered_by == "title"
    assert form.reviewers_by_track[track] == {reviewer_a}
    assert form.reviewers_by_track[None] == {reviewer_b}
