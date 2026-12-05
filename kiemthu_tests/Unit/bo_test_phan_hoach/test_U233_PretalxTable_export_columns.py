# U233 (PretalxTable.export_columns) — Bộ test Phân hoạch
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


def test_U233_BB_01():
    table = _t()
    assert [c.name for c in table.export_columns] == ["title", "state"]


def test_U233_BB_02():
    table = _t(extra=[("c", tables.Column(exclude_from_export=True))])
    table.columns.hide("state")
    assert [c.name for c in table.export_columns] == ["title"]


def test_U233_BB_03():
    table = _t(extra=[("code", tables.Column())])
    table.columns.hide("state")
    assert [c.name for c in table.export_columns] == ["title"]


def test_U233_BB_04():
    table = _t()
    table.columns.hide("state")
    assert "state" not in [c.name for c in table.export_columns]


def test_U233_BB_05():
    table = _t()
    table.export_columns  # noqa: B018
    table._set_columns(["state"])
    assert [c.name for c in table.export_columns] == ["state"]
