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


def test_question_answer_filter_empty_value_applies_empty_q():
    log = []
    flt = _make_question_answer_filter(options=[], log=log)
    qs = _DummyTargetQS()

    flt.filter(qs, [])

    assert log == []
    assert qs.queries == [Q()]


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
