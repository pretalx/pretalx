# U123 (QuestionAnswerFilter.filter) — Bộ test Hộp trắng (C2)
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


def test_question_answer_filter_concrete_with_options():
    log = []
    flt = _make_question_answer_filter(options=[SimpleNamespace(pk=10)], log=log)
    qs = _DummyTargetQS()

    result = flt.filter(qs, ["10", "11"])

    assert result is qs
    assert ("base", "filter", (), {"options__pk__in": ["10", "11"]}) in log
    assert len(qs.queries) == 1
    assert len(qs.queries[0].children) == 1


def test_question_answer_filter_concrete_without_options():
    log = []
    flt = _make_question_answer_filter(options=[], log=log)
    qs = _DummyTargetQS()

    flt.filter(qs, ["yes"])

    assert ("base", "filter", (), {"answer__in": ["yes"]}) in log
    assert len(qs.queries[0].children) == 1


def test_question_answer_filter_answered_and_unanswered_sentinels():
    log = []
    flt = _make_question_answer_filter(options=[], log=log)
    qs = _DummyTargetQS()

    flt.filter(qs, [submission_filters.ANSWERED, submission_filters.UNANSWERED])

    assert any(
        entry[0] == "base"
        and entry[1] == "filter"
        and len(entry[2]) == 1
        and isinstance(entry[2][0], Q)
        for entry in log
    )
    assert ("base", "filter", (), {"submission__isnull": False}) in log
    assert len(qs.queries[0].children) == 2
