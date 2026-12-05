# U316 (AnswerOptionViewSet.get_queryset) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db import transaction
from pretalx.api.views import question as question_views
from pretalx.submission.models import QuestionVariant


pytestmark = pytest.mark.unit

class _DummyAnswerOptionQuery:
    def __init__(self):
        self.filter_kwargs = None
        self.select_related_args = None
        self.prefetch_calls = []

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        return self

    def select_related(self, *fields):
        self.select_related_args = fields
        return self

    def prefetch_related(self, *fields):
        self.prefetch_calls.append(fields)
        return self


@pytest.mark.parametrize(
    ("expanded", "expected_prefetches"),
    (
        ((), []),
        (
            ("question.tracks", "question.submission_types"),
            [("question__tracks",), ("question__submission_types",)],
        ),
    ),
)
def test_answer_option_get_queryset(monkeypatch, expanded, expected_prefetches):
    query = _DummyAnswerOptionQuery()
    questions = ["q1"]
    monkeypatch.setattr(question_views, "AnswerOption", SimpleNamespace(objects=query))
    monkeypatch.setattr(
        question_views, "questions_for_user", lambda event, user: questions
    )

    view = question_views.AnswerOptionViewSet()
    event = SimpleNamespace(slug="ev")
    user = SimpleNamespace(pk=1)
    monkeypatch.setattr(
        question_views.AnswerOptionViewSet, "event", property(lambda self: event)
    )
    view.request = SimpleNamespace(user=user)
    monkeypatch.setattr(
        view,
        "check_expanded_fields",
        lambda *fields: [field for field in fields if field in expanded],
    )

    result = view.get_queryset()

    assert result is query
    assert query.filter_kwargs == {
        "question__in": questions,
        "question__variant__in": [
            QuestionVariant.CHOICES,
            QuestionVariant.MULTIPLE,
        ],
    }
    assert query.select_related_args == (
        "question",
        "question__event",
        "question__event__cfp",
    )
    assert query.prefetch_calls == expected_prefetches
