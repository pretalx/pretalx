# U127 (SubmissionViewSet.get_queryset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.views import submission as submission_views


pytestmark = pytest.mark.unit

class _DummyQuery:
    def __init__(self):
        self.prefetch_related_calls = []
        self.order_by_args = None

    def prefetch_related(self, *fields):
        self.prefetch_related_calls.append(fields)
        return self

    def order_by(self, *fields):
        self.order_by_args = fields
        return self

def _make_view(
    monkeypatch,
    *,
    event=True,
    speakers_expanded=False,
    can_change=False,
    request_availabilities=False,
    answer_prefetches_map=None,
    attendee_signup=False,
):
    query = _DummyQuery()
    sentinel_qs = SimpleNamespace(name="default-queryset")
    current_schedule = SimpleNamespace(pk=5)
    event_obj = (
        SimpleNamespace(
            cfp=SimpleNamespace(request_availabilities=request_availabilities),
            current_schedule=current_schedule,
            get_feature_flag=lambda name: name == "attendee_signup" and attendee_signup,
        )
        if event
        else None
    )

    monkeypatch.setattr(
        submission_views, "submissions_for_user", lambda ev, usr: query
    )
    monkeypatch.setattr(
        submission_views, "sorted_speakers_prefetch", lambda: "sorted-speakers"
    )
    monkeypatch.setattr(
        submission_views, "current_slots_prefetch", lambda ev: "current-slots"
    )
    monkeypatch.setattr(
        submission_views,
        "Prefetch",
        lambda lookup, queryset=None: ("Prefetch", lookup, queryset),
    )
    monkeypatch.setattr(
        submission_views,
        "Answer",
        SimpleNamespace(objects=SimpleNamespace(select_related=lambda *a: "answer-qs")),
    )

    view = submission_views.SubmissionViewSet()
    view.queryset = sentinel_qs
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))
    monkeypatch.setattr(
        submission_views.SubmissionViewSet, "event", property(lambda self: event_obj)
    )
    monkeypatch.setattr(
        submission_views.SubmissionViewSet,
        "can_change_submissions",
        property(lambda self: can_change),
    )
    monkeypatch.setattr(
        view, "expands_path", lambda path: path == "speakers" and speakers_expanded
    )
    prefetches_map = answer_prefetches_map or {}
    monkeypatch.setattr(
        view, "answer_prefetches", lambda prefix: list(prefetches_map.get(prefix, ()))
    )
    return view, query, sentinel_qs, current_schedule


def test_submission_get_queryset_returns_default_without_event(monkeypatch):
    view, _, sentinel_qs, _ = _make_view(monkeypatch, event=False)

    assert view.get_queryset() is sentinel_qs


def test_submission_get_queryset_minimal(monkeypatch):
    view, query, _, _ = _make_view(
        monkeypatch,
        speakers_expanded=False,
        can_change=False,
        answer_prefetches_map={},
        attendee_signup=False,
    )

    result = view.get_queryset()

    assert result is query
    assert query.order_by_args == ("code",)
    assert query.prefetch_related_calls == [
        (
            "sorted-speakers",
            ("Prefetch", "answers", "answer-qs"),
            "current-slots",
            "tags",
            "resources",
        )
    ]


def test_submission_get_queryset_speakers_expanded_without_availabilities(monkeypatch):
    view, query, _, _ = _make_view(
        monkeypatch,
        speakers_expanded=True,
        can_change=True,
        request_availabilities=False,
    )

    view.get_queryset()

    base_prefetches = query.prefetch_related_calls[0]
    assert ("Prefetch", "speakers__answers", "answer-qs") in base_prefetches
    assert "speakers__availabilities" not in base_prefetches


def test_submission_get_queryset_all_expansions_and_signup_annotation(monkeypatch):
    annotated_qs = SimpleNamespace(name="annotated")
    annotate_calls = []
    monkeypatch.setattr(
        submission_views,
        "annotate_submission_signup_status",
        lambda qs, sched: annotate_calls.append((qs, sched)) or annotated_qs,
    )
    view, query, _, current_schedule = _make_view(
        monkeypatch,
        speakers_expanded=True,
        can_change=True,
        request_availabilities=True,
        answer_prefetches_map={"answers": ["ans-extra"], "speakers.answers": ["spk-extra"]},
        attendee_signup=True,
    )

    result = view.get_queryset()

    assert result is annotated_qs
    assert annotate_calls == [(query, current_schedule)]
    base_prefetches = query.prefetch_related_calls[0]
    assert "speakers__availabilities" in base_prefetches
    assert "reviews" in base_prefetches
    assert "assigned_reviewers" in base_prefetches
    assert "invitations" in base_prefetches
    assert query.prefetch_related_calls[1] == ("ans-extra", "spk-extra")
