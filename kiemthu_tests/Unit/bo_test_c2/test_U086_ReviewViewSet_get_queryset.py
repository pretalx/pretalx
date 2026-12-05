# U086 (ReviewViewSet.get_queryset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.api.views import review as review_views


pytestmark = pytest.mark.unit

class _DummyQuery:
    def __init__(self):
        self.none_called = False
        self.filter_kwargs = None
        self.select_related_calls = []
        self.prefetch_related_calls = []
        self.with_scores_called = False
        self.order_by_args = None

    def none(self):
        self.none_called = True
        return self

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        self.select_related_calls.append(fields)
        return self

    def with_scores(self):
        self.with_scores_called = True
        return self

    def prefetch_related(self, *fields):
        self.prefetch_related_calls.append(fields)
        return self

    def order_by(self, *fields):
        self.order_by_args = fields
        return self

def _make_view(monkeypatch, *, event=True, is_anonymous=False, expand=""):
    review_query = _DummyQuery()
    answer_query = _DummyQuery()
    monkeypatch.setattr(review_views, "Review", SimpleNamespace(objects=review_query))
    monkeypatch.setattr(review_views, "Answer", SimpleNamespace(objects=answer_query))
    monkeypatch.setattr(
        review_views, "Prefetch", lambda lookup, queryset=None: ("Prefetch", lookup, queryset)
    )

    view = review_views.ReviewViewSet()
    event_obj = SimpleNamespace(slug="ev") if event else None
    visible_submissions = ["sub1"]
    monkeypatch.setattr(
        review_views.ReviewViewSet, "event", property(lambda self: event_obj)
    )
    monkeypatch.setattr(
        review_views.ReviewViewSet,
        "visible_submissions",
        property(lambda self: visible_submissions),
    )
    view.request = SimpleNamespace(
        event=event_obj,
        user=SimpleNamespace(is_anonymous=is_anonymous),
        query_params={"expand": expand},
    )
    expanded_set = {f.strip() for f in expand.split(",") if f.strip()}
    monkeypatch.setattr(
        view,
        "check_expanded_fields",
        lambda *fields: [field for field in fields if field in expanded_set],
    )
    return view, review_query


@pytest.mark.parametrize(
    ("event", "is_anonymous"),
    (
        (False, False),
        (True, True),
    ),
)
def test_review_get_queryset_returns_none_without_event_or_for_anonymous(
    monkeypatch, event, is_anonymous
):
    view, query = _make_view(monkeypatch, event=event, is_anonymous=is_anonymous)

    result = view.get_queryset()

    assert result is query
    assert query.none_called is True
    assert query.filter_kwargs is None


def test_review_get_queryset_without_expands(monkeypatch):
    view, query = _make_view(monkeypatch, expand="")

    result = view.get_queryset()

    assert result is query
    assert query.with_scores_called is True
    assert query.order_by_args == ("pk",)
    assert query.select_related_calls == [("submission", "submission__event", "user")]
    assert len(query.prefetch_related_calls) == 1


def test_review_get_queryset_with_all_expands(monkeypatch):
    view, query = _make_view(
        monkeypatch,
        expand=(
            "scores.category,submission.speakers,submission.track,"
            "submission.submission_type,user,submission.tags,submission.assigned_reviewers"
        ),
    )

    result = view.get_queryset()

    assert result is query
    assert ("submission__submission_type", "submission__track") in query.select_related_calls
    assert ("submission__track", "submission__submission_type", "user") in query.select_related_calls
    assert ("submission__resources",) in query.prefetch_related_calls
    assert ("scores__category__limit_tracks",) in query.prefetch_related_calls
    assert (
        ("Prefetch", "submission__speakers__submissions", ["sub1"]),
    ) in query.prefetch_related_calls
    assert (
        "submission__tags",
        "submission__assigned_reviewers",
        "submission__speakers__user",
    ) in query.prefetch_related_calls
