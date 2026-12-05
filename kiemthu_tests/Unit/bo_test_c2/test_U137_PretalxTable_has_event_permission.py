# U137 (PretalxTable.has_event_permission) — Bộ test Hộp trắng (C2)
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


def test_pretalx_table_has_event_permission_branches():
    event = SimpleNamespace(pk=1)
    user = SimpleNamespace(pk=5, has_perm=lambda perm, ev: (perm, ev) == ("ev.view", event))
    table = _SampleTable(data=[], event=event, user=user, has_update_permission=False, has_delete_permission=False)

    assert table.has_event_permission("") is False

    table.event = None
    assert table.has_event_permission("ev.view") is False
    table.event = event

    table.user = SimpleNamespace(pk=None)
    assert table.has_event_permission("ev.view") is False
    table.user = user

    # Dotted permission delegates directly
    assert table.has_event_permission("ev.view") is True
    assert table.has_event_permission("ev.other") is False

    # Non-dotted permission without Meta.model
    assert table.has_event_permission("view") is False

    # Non-dotted permission with Meta.model without get_perm
    table.Meta = SimpleNamespace(model=SimpleNamespace())
    assert table.has_event_permission("view") is False

    # Non-dotted permission with Meta.model.get_perm
    table.Meta = SimpleNamespace(model=SimpleNamespace(get_perm=lambda p: f"ev.{p}"))
    assert table.has_event_permission("view") is True
