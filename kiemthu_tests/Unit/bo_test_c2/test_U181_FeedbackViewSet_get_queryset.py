# U181 (FeedbackViewSet.get_queryset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.views import feedback as feedback_views


pytestmark = pytest.mark.unit

class _DummyFeedbackQuery:
    def __init__(self):
        self.filter_kwargs = None
        self.select_related_calls = []
        self.none_called = False

    def none(self):
        self.none_called = True
        return self

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        self.select_related_calls.append(fields)
        return self

def _make_view(monkeypatch, *, is_anonymous=False, expanded=()):
    query = _DummyFeedbackQuery()
    monkeypatch.setattr(feedback_views.Feedback, "objects", query)

    view = feedback_views.FeedbackViewSet()
    event = SimpleNamespace(slug="ev")
    monkeypatch.setattr(
        feedback_views.FeedbackViewSet, "event", property(lambda self: event)
    )
    view.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=is_anonymous))
    monkeypatch.setattr(
        view,
        "check_expanded_fields",
        lambda *fields: [field for field in fields if field in expanded],
    )
    return view, query


def test_feedback_get_queryset_returns_none_for_anonymous_user(monkeypatch):
    view, query = _make_view(monkeypatch, is_anonymous=True)

    result = view.get_queryset()

    assert result is query
    assert query.none_called is True
    assert query.filter_kwargs is None


def test_feedback_get_queryset_without_expands(monkeypatch):
    view, query = _make_view(monkeypatch, is_anonymous=False, expanded=())

    result = view.get_queryset()

    assert result is query
    assert query.filter_kwargs == {"talk__event": view.event}
    assert query.select_related_calls == [("talk", "talk__event", "speaker")]


def test_feedback_get_queryset_with_all_expands(monkeypatch):
    view, query = _make_view(
        monkeypatch,
        is_anonymous=False,
        expanded=(
            "submission",
            "speaker",
            "submission.track",
            "submission.submission_type",
        ),
    )

    result = view.get_queryset()

    assert result is query
    assert query.select_related_calls == [
        ("talk", "talk__event", "speaker"),
        ("talk__submission_type", "talk__track"),
        ("speaker__user", "speaker__profile_picture"),
        ("talk__track", "talk__submission_type"),
    ]
