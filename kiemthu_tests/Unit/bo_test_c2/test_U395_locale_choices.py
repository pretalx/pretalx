# U395 (_locale_choices) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize(
    ("named_locales", "counts", "expected"),
    (
        ([("en", "English"), ("de", "German")], {"en": 3}, [("en", 3), ("de", 0)]),
        ([], {}, []),
    ),
)
def test_locale_choices_maps_counts(monkeypatch, named_locales, counts, expected):
    monkeypatch.setattr(
        submission_filters, "_scoped_submissions", lambda bound: "scoped-qs"
    )
    monkeypatch.setattr(
        submission_filters, "submission_field_counts", lambda qs, field: counts
    )
    bound = SimpleNamespace(event=SimpleNamespace(named_content_locales=named_locales))

    choices = submission_filters._locale_choices(bound)

    assert [(c.value, c.count) for c in choices] == expected
