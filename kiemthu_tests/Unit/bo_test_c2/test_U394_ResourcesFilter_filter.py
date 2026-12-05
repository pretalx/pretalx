# U394 (ResourcesFilter.filter) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.models import Exists, Q
from django.db.models.expressions import NegatedExpression
from pretalx.submission.interfaces import filters as submission_filters


pytestmark = pytest.mark.unit

class _DummyAnswerQS:
    def __init__(self, log, tag="base"):
        self.log = log
        self.tag = tag

    def filter(self, *args, **kwargs):
        self.log.append((self.tag, "filter", args, kwargs))
        return _DummyAnswerQS(self.log, tag=f"{self.tag}->filtered")

    def values_list(self, field, flat=False):
        self.log.append((self.tag, "values_list", field, flat))
        return [1, 2]

class _DummyTargetQS:
    def __init__(self):
        self.queries = []

    def filter(self, query):
        self.queries.append(query)
        return self

def _make_question_answer_filter(options, log):
    flt = submission_filters.QuestionAnswerFilter.__new__(
        submission_filters.QuestionAnswerFilter
    )
    flt.question = SimpleNamespace(pk=7)
    flt.answer_field = "submission"
    flt.options = options
    flt._answers = lambda: _DummyAnswerQS(log)
    return flt


@pytest.mark.parametrize("value", (True, False))
def test_resources_filter_applies_exists_or_negated_exists(monkeypatch, value):
    flt = submission_filters.ResourcesFilter.__new__(
        submission_filters.ResourcesFilter
    )
    dummy_active_qs = submission_filters.Resource.objects.none()
    captured = {}

    def fake_resource_filter(*args, **kwargs):
        captured["args"] = args
        captured["kwargs"] = kwargs
        return dummy_active_qs

    monkeypatch.setattr(
        submission_filters.Resource.objects, "filter", fake_resource_filter
    )
    qs = _DummyTargetQS()

    result = flt.filter(qs, value)

    assert result is qs
    assert "submission" in captured["kwargs"]
    query = qs.queries[0]
    if value:
        assert isinstance(query, Exists)
    else:
        assert isinstance(query, NegatedExpression)
        assert isinstance(query.expression, Exists)
