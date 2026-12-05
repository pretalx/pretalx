# U033 (PretalxTable._apply_ordering) — Bộ test Hộp trắng (C2)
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


def test_pretalx_table_apply_ordering_branches():
    table = _SampleTable(data=[])
    qs = _DummyQuerySet()

    # Empty ordering returns queryset untouched
    assert table._apply_ordering(qs, []) is qs

    # Missing column / unorderable column -> no order_by call
    table.columns["static_col"].column.order_by = ()
    assert table._apply_ordering(qs, ["missing", "static_col"]) is qs
    assert qs.ordered_by == []

    # FunctionOrderMixin column, custom ordering column, bound_column.order_by variants, and model field
    class _OrderedTable(PretalxTable):
        fn_col = tables.Column()
        custom_col = tables.Column()
        asc_accessor = tables.Column(order_by=("field_a", "-field_b"))
        desc_accessor = tables.Column(order_by=("-field_c", "field_d"))
        model_field = tables.Column(order_by=())
        default_columns = ("fn_col",)

    otable = _OrderedTable(data=[])
    otable.columns["fn_col"].column.order_function_lookup = "fn_lookup"
    otable.columns["fn_col"].column.apply_function_ordering = (
        lambda q, desc: (q, ["-fn_key" if desc else "fn_key"])
    )
    otable.columns["custom_col"].column.apply_custom_ordering = (
        lambda q, desc: (q, ["-custom_key" if desc else "custom_key"])
    )
    # Force model_field to have empty order_by so it falls through to _is_model_field
    otable.columns["model_field"].column.order_by = ()

    class _FakeMetaModel:
        class _meta:
            @staticmethod
            def get_field(name):
                if name != "model_field":
                    raise FieldDoesNotExist(name)
                return object()

    otable.Meta = SimpleNamespace(model=_FakeMetaModel)

    qs2 = _DummyQuerySet()
    otable._apply_ordering(
        qs2,
        ["-fn_col", "custom_col", "-asc_accessor", "desc_accessor", "-model_field"],
    )
    assert qs2.ordered_by == [
        (
            "-fn_key",
            "custom_key",
            "-field_a",
            "-field_b",
            "field_c",
            "field_d",
            "-model_field",
            "pk",
        )
    ]

    # Positive model_field and non-descending asc_accessor
    qs3 = _DummyQuerySet()
    otable._apply_ordering(qs3, ["model_field", "asc_accessor"])
    assert qs3.ordered_by == [("model_field", "field_a", "field_b", "pk")]
