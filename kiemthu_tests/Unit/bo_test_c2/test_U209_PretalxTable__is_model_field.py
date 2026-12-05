# U209 (PretalxTable._is_model_field) — Bộ test Hộp trắng (C2)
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


def test_pretalx_table_is_model_field_branches():
    table = _SampleTable(data=[])
    assert table._is_model_field("title") is False

    class _FakeModel:
        class _meta:
            @staticmethod
            def get_field(name):
                if name == "title":
                    return object()
                raise FieldDoesNotExist(name)

    table.Meta = SimpleNamespace(model=_FakeModel)
    assert table._is_model_field("title") is True
    assert table._is_model_field("unknown") is False
