# U033 (PretalxTable._apply_ordering) — Bộ test Phân hoạch
from types import SimpleNamespace
import django_tables2 as tables
import pytest
from django.contrib.auth.models import AnonymousUser
from django.db.models.functions import Lower
from django_tables2.utils import OrderByTuple
from pretalx.common.tables.columns import Column, QuestionColumn, SortableColumn
from pretalx.common.tables.table import PretalxTable, QuestionColumnMixin
from pretalx.submission.models import Submission
from tests.factories import (
    AnswerFactory,
    EventFactory,
    QuestionFactory,
    SubmissionFactory,
    UserFactory,
)
from tests.utils import make_orga_user, make_request


class _Table(PretalxTable):
    default_columns = ("title",)
    pk = tables.Column(orderable=False, empty_values=())
    title = tables.Column(verbose_name="Title")
    state = tables.Column(verbose_name="State")
    actions = tables.Column(orderable=False, empty_values=())

    class Meta:
        model = Submission
        fields = ()

class _Plain(PretalxTable):
    default_columns = ("title",)
    title = tables.Column()
    state = tables.Column()

class _QTable(QuestionColumnMixin, _Table):
    pass

def _t(data=(), extra=None, cls=_Table, **kwargs):
    kwargs.setdefault("has_update_permission", False)
    kwargs.setdefault("has_delete_permission", False)
    return cls(data=list(data) if isinstance(data, tuple) else data,
               extra_columns=extra or [], **kwargs)

def _names(table):
    return [column.name for column in table.columns]

@pytest.fixture
def qsetup(db):
    event = EventFactory()
    q1, q2 = QuestionFactory(event=event), QuestionFactory(event=event)
    return event, q1, q2

def _qtable(event, questions, subs):
    qs = Submission.objects.filter(pk__in=[s.pk for s in subs]).order_by("pk")
    return _t(qs, cls=_QTable, event=event, questions=questions)

@pytest.fixture
def event(db):
    return EventFactory()

def _rec(pk, title, state="submitted", code=None):
    return SimpleNamespace(pk=pk, title=title, state=state, code=code)

def _str_rows(rows):
    return [[str(v) if not isinstance(v, int) else v for v in row] for row in rows]

_SENTINEL = OrderByTuple(("state",))

def _applied(old, extra=None):
    table = _t(extra=extra)
    table._ordering_applied = True
    table._order_by = OrderByTuple(old)
    return table

def _letters(names):
    return [(n, tables.Column()) for n in names]

@pytest.fixture
def subs_qs(db):
    return Submission.objects.all()

def _configure(event, user=None, path="/", headers=None, prefs=None):
    if prefs:
        preferences = user.get_event_preferences(event)
        for key, value in prefs.items():
            preferences.set(f"tables._Table.{key}", value)
        preferences.save()
    SubmissionFactory(event=event, title="a")
    SubmissionFactory(event=event, title="b")
    table = _t(Submission.objects.filter(event=event), event=event, user=user)
    request = make_request(event, user=user, path=path, headers=headers)
    return table, table.configure(request)


def test_U033_BB_01(subs_qs):
    assert _t(subs_qs)._apply_ordering(subs_qs, []) is subs_qs


def test_U033_BB_02(subs_qs):
    col = SortableColumn(order_by={"title": Lower("title")})
    qs = _t(subs_qs, extra=[("title", col)])._apply_ordering(subs_qs, ["title"])
    assert "_sort_title" in qs.query.annotations
    assert qs.query.order_by == ("_sort_title", "pk")


def test_U033_BB_03(subs_qs):
    question = QuestionFactory()
    name = f"question_{question.id}"
    table = _t(subs_qs, extra=[(name, QuestionColumn(question=question))])
    qs = table._apply_ordering(subs_qs, [f"-{name}"])
    annotation = f"_question_{question.id}_answer"
    assert annotation in qs.query.annotations
    assert qs.query.order_by == (f"-{annotation}", "pk")


@pytest.mark.parametrize(
    "column, ordering, expected",
    [
        (Column(order_by=("speakers__name",)), ["-col"], ("-speakers__name", "pk")),
        (Column(order_by=("-created",)), ["col"], ("created", "pk")),
    ],
    ids=["U033-BB-04", "U033-BB-05"],
)
def test_apply_ordering_accessor(subs_qs, column, ordering, expected):
    qs = _t(subs_qs, extra=[("col", column)])._apply_ordering(subs_qs, ordering)
    assert qs.query.order_by == expected


def test_U033_BB_06(subs_qs):
    table = _t(subs_qs, extra=[("state", tables.Column(order_by=()))])
    assert table._apply_ordering(subs_qs, ["-state"]).query.order_by == ("-state", "pk")


def test_U033_BB_07(subs_qs):
    assert _t(subs_qs)._apply_ordering(subs_qs, ["unknown"]) is subs_qs


def test_U033_BB_08(subs_qs):
    table = _t(subs_qs, extra=[("x", tables.Column(order_by=()))])
    assert table._apply_ordering(subs_qs, ["x"]) is subs_qs
