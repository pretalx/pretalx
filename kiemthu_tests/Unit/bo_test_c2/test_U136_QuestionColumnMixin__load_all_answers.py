# U136 (QuestionColumnMixin._load_all_answers) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import django_tables2 as tables
import pytest
from django.core.exceptions import FieldDoesNotExist
from django.test import RequestFactory
from django_tables2.utils import OrderByTuple
from pretalx.common.tables.columns import QuestionColumn
from pretalx.common.tables.table import PretalxTable, QuestionColumnMixin
from pretalx.submission.models import Answer


pytestmark = pytest.mark.unit

class _DummyQuerySet:
    def __init__(self, items=None, order_by=None):
        self.items = list(items or [])
        self.ordered_by = []
        if order_by is not None:
            self.query = SimpleNamespace(order_by=order_by)

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __getitem__(self, item):
        return self.items[item]

    def order_by(self, *fields):
        self.ordered_by.append(fields)
        return self

class _DummyAnswerQuery:
    def __init__(self, answers):
        self._answers = answers
        self.select_related_args = None
        self.prefetch_related_args = None

    def select_related(self, *args):
        self.select_related_args = args
        return self

    def prefetch_related(self, *args):
        self.prefetch_related_args = args
        return self._answers

class _SampleTable(PretalxTable):
    pk = tables.Column()
    code = tables.Column()
    title = tables.Column()
    state = tables.Column()
    secret = tables.Column(exclude_from_export=True)
    static_col = tables.Column(orderable=False)
    actions = tables.Column(orderable=False)

    default_columns = ("title", "state")

class _NoSpecialColumnsTable(PretalxTable):
    title = tables.Column()
    export_col = tables.Column(visible=False)
    default_columns = ("title",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.columns["export_col"].column.export_only = True

class _QuestionTable(QuestionColumnMixin, PretalxTable):
    title = tables.Column()
    default_columns = ("title",)

class _DummyPreferences:
    def __init__(self, initial=None):
        self.data = dict(initial or {})
        self.set_calls = []

    def get(self, key, default=None):
        return self.data.get(key, default)

    def set(self, key, value, commit=False):
        self.data[key] = value
        self.set_calls.append((key, value, commit))


def test_question_column_mixin_load_all_answers_empty_records():
    table = _QuestionTable(data=[], questions=[])

    table._load_all_answers()

    assert table._answers_cache == {}


def test_question_column_mixin_load_all_answers_populates_and_handles_zero_answers(
    monkeypatch,
):
    q1 = SimpleNamespace(id=10, question="Q1", variant="text")
    records = [SimpleNamespace(pk=1), SimpleNamespace(pk=2)]
    captured_filters = []

    def fake_filter(**kwargs):
        captured_filters.append(kwargs)
        return _DummyQuerySet()

    # Use _DummyAnswerQuery for empty and populated runs
    answers_to_return = []

    def fake_answer_filter(**kwargs):
        captured_filters.append(kwargs)
        return _DummyAnswerQuery(answers_to_return)

    monkeypatch.setattr(Answer.objects, "filter", fake_answer_filter)

    table = _QuestionTable(data=records, questions=[q1])
    table._load_all_answers()
    assert table._answers_cache == {}
    assert captured_filters[-1]["submission_id__in"] == [1, 2]
    assert captured_filters[-1]["question__in"] == [q1]

    ans1 = SimpleNamespace(submission_id=1, question_id=10, answer="yes")
    answers_to_return.append(ans1)
    table._load_all_answers()
    assert table._answers_cache == {1: {10: ans1}}
