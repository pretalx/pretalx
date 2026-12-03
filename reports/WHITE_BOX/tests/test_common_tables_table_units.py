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


def test_pretalx_table_export_columns_and_as_values():
    records = [
        SimpleNamespace(pk=1, code="ABC", title="First", state="accepted", secret="x", static_col="s", actions="a"),
        SimpleNamespace(pk=2, code=None, title="Second", state="submitted", secret="y", static_col="s2", actions="a2"),
    ]
    table = _SampleTable(data=records)

    export_names = [c.name for c in table.export_columns]
    assert export_names == ["title", "state", "static_col"]

    rows = list(table.as_values(exclude_columns=["static_col"]))
    assert len(rows) == 3
    assert rows[0][0] == "ID"
    assert len(rows[0]) == 3
    assert rows[1] == ["ABC", "First", "accepted"]
    assert rows[2] == [2, "Second", "submitted"]

    empty_table = _SampleTable(data=[])
    assert len(list(empty_table.as_values())) == 1


@pytest.mark.parametrize(
    ("order_by", "expected"),
    (
        (None, None),
        (["title"], None),
        (["unknown", "pk"], None),
        (["title", "-pk"], ("title",)),
    ),
)
def test_pretalx_table_reflect_data_ordering(order_by, expected):
    qs = _DummyQuerySet(order_by=order_by)
    table = _SampleTable(data=[])
    table.data.data = qs
    table._reflect_data_ordering()

    if expected is None:
        assert not table.order_by
    else:
        assert tuple(table.order_by) == expected


def test_pretalx_table_order_by_setter_branches():
    table = _SampleTable(data=[])

    # _ordering_applied is False -> delegates to parent setter
    table.order_by = "title"
    assert tuple(table.order_by) == ("title",)

    # _ordering_applied is True with empty/None value
    table._ordering_applied = True
    table.order_by = None
    assert tuple(table.order_by) == ()

    # _ordering_applied is True with string, invalid, and unorderable columns
    table.order_by = "title,-static_col,nonexistent,state"
    assert tuple(table.order_by) == ("title", "state")

    # _ordering_applied is True with single new valid sort preserves lower levels without duplicating
    table._order_by = OrderByTuple(["code", "-title", "-state"])
    table.order_by = ["title"]
    assert tuple(table.order_by) == ("title", "-state")

    # _ordering_applied is True when single valid sort and _order_by has < 2 levels
    table._order_by = OrderByTuple(["title"])
    table.order_by = ["state"]
    assert tuple(table.order_by) == ("state",)


def test_pretalx_table_current_ordering():
    table = _SampleTable(data=[])
    assert table.current_ordering == []

    table._ordering_applied = True
    table.order_by = ["title", "-state"]
    assert table.current_ordering == [
        {"column": "title", "direction": "asc"},
        {"column": "state", "direction": "desc"},
    ]


def test_pretalx_table_set_columns_branches():
    table = _SampleTable(data=[])
    table._set_columns(["state", "missing", "title"])
    assert table.sequence[0] == "pk"
    assert table.sequence[-1] == "actions"
    assert table.columns["state"].visible is True
    assert table.columns["title"].visible is True
    assert table.columns["secret"].visible is False

    # Export-only column excluded when for_export=False, included when for_export=True
    no_special = _NoSpecialColumnsTable(data=[], for_export=False)
    no_special._set_columns(["export_col", "title"])
    assert no_special.columns["export_col"].visible is False
    assert no_special.columns["title"].visible is True

    no_special.for_export = True
    no_special._set_columns(["export_col", "title"])
    assert no_special.columns["export_col"].visible is True


def test_pretalx_table_validate_ordering_branches():
    table = _SampleTable(data=[])

    assert table._validate_ordering(None) is None
    assert table._validate_ordering([]) == []
    assert table._validate_ordering(["pk", "actions", "static_col", "missing"]) is None
    assert table._validate_ordering(["-title", "title", "state", "static_col"]) == [
        "-title",
        "state",
    ]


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


def test_pretalx_table_merge_ordering_branches():
    table = _SampleTable(data=[])

    assert table._merge_ordering([], ["title"]) == []
    assert table._merge_ordering(["title"], []) == ["title"]
    assert table._merge_ordering(["title", "state"], ["code", "pk"]) == ["title", "state"]
    assert table._merge_ordering(["title"], ["code"]) == ["title"]
    assert table._merge_ordering(["title"], ["code", "-state"]) == ["title", "-state"]


def test_pretalx_table_configure_branches():
    rf = RequestFactory()

    # Unauthenticated, no print header, no ordering
    table = _SampleTable(data=_DummyQuerySet())
    req1 = rf.get("/table/")
    req1.user = SimpleNamespace(is_authenticated=False)
    assert table.configure(req1) is None
    assert table.columns["title"].visible is True
    assert table.columns["state"].visible is True
    assert table._ordering_applied is False

    # Authenticated, print header override, new valid ordering saved and applied
    prefs = _DummyPreferences(
        {
            f"tables.{table.name}.columns": ["state"],
            f"tables.{table.name}.page_size": 50,
            f"tables.{table.name}.ordering": ["state", "code"],
        }
    )
    user = SimpleNamespace(
        is_authenticated=True,
        get_event_preferences=lambda ev: prefs,
    )
    qs = _DummyQuerySet()
    table2 = _SampleTable(data=[], event=SimpleNamespace(pk=1), user=user, has_update_permission=False, has_delete_permission=False)
    table2.data.data = qs
    req2 = rf.get(
        "/table/",
        {"print": ["title", "missing"], "sort": ["-title"]},
        HTTP_HX_PRETALX_PRINT="true",
    )
    req2.user = user
    assert table2.configure(req2) == 50
    assert table2.columns["title"].visible is True
    assert table2.columns["state"].visible is False
    assert table2._ordering_applied is True
    assert tuple(table2.order_by) == ("-title", "code")
    assert qs.ordered_by == [("-title", "code", "pk")]
    assert prefs.set_calls == [(f"tables.{table2.name}.ordering", ["-title", "code"], True)]

    # Authenticated, invalid new ordering does not save; no new ordering falls back to saved ordering
    prefs2 = _DummyPreferences({f"tables.{table2.name}.ordering": ["state"]})
    user2 = SimpleNamespace(is_authenticated=True, get_event_preferences=lambda ev: prefs2)

    table3 = _SampleTable(data=_DummyQuerySet(), event=SimpleNamespace(pk=1), user=user2, has_update_permission=False, has_delete_permission=False)
    req3 = rf.get("/table/", {"sort": ["static_col"]})
    req3.user = user2
    table3.configure(req3)
    assert prefs2.set_calls == []
    assert table3._ordering_applied is False

    table4 = _SampleTable(data=[], event=SimpleNamespace(pk=1), user=user2, has_update_permission=False, has_delete_permission=False)
    table4.data.data = _DummyQuerySet()
    req4 = rf.get("/table/")
    req4.user = user2
    table4.configure(req4)
    assert table4._ordering_applied is True
    assert tuple(table4.order_by) == ("state",)
