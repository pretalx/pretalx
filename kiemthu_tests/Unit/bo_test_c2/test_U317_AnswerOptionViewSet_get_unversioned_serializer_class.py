# U317 (AnswerOptionViewSet.get_unversioned_serializer_class) — Bộ test Hộp trắng (C2)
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


def test_answer_option_get_unversioned_serializer_class():
    view = question_views.AnswerOptionViewSet()

    view.action = "create"
    assert (
        view.get_unversioned_serializer_class()
        is question_views.AnswerOptionCreateSerializer
    )

    view.action = "list"
    assert view.get_unversioned_serializer_class() is view.serializer_class
