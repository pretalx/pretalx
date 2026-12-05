# U393 (question_scope_filters) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize("has_active_tracks", (True, False))
def test_question_scope_filters_structure_and_querysets(has_active_tracks):
    result = submission_filters.question_scope_filters(context={})
    assert [flt.name for flt in result] == ["role", "track", "submission_type"]

    bound = SimpleNamespace(
        event=SimpleNamespace(
            has_active_tracks=has_active_tracks,
            tracks=SimpleNamespace(all=lambda: ["track-1"]),
            submission_types=SimpleNamespace(all=lambda: ["type-1"]),
        )
    )
    track_qs = result[1]._queryset(bound)
    type_qs = result[2]._queryset(bound)

    assert track_qs == (["track-1"] if has_active_tracks else [])
    assert type_qs == ["type-1"]
