"""V2-032 (PretalxTable.configure) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): header HX-Pretalx-Print, GET ?print=, request.user.is_authenticated, GET ordering (prefixed_order_by_field), Input [self, request] → preferences đã lưu (ordering/columns/page_size)
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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

def test_U093_BB_01(event):
    table, result = _configure(event)
    assert result is None
    assert _names(table) == ["pk", "title", "actions"]
    assert table._ordering_applied is False

def test_U093_BB_02(event):
    user = UserFactory()
    table, _ = _configure(event, user, path="/?sort=-title")
    user.event_preferences_cache.clear()
    assert user.get_event_preferences(event).get("tables._Table.ordering") == ["-title"]
    assert table.data.data.query.order_by == ("-title", "pk")
    assert tuple(table._order_by) == ("-title",)
    assert table._ordering_applied is True

def test_U093_BB_03(event):
    user = UserFactory()
    table, _ = _configure(event, user, path="/?sort=unknown")
    user.event_preferences_cache.clear()
    assert user.get_event_preferences(event).get("tables._Table.ordering") is None
    assert table._ordering_applied is False

def test_U093_BB_04(event, mocker):
    user = UserFactory()
    prefs = {"ordering": ["state", "deleted_q"], "columns": ["state"], "page_size": 50}
    table, result = _configure(event, user, prefs=prefs)
    assert result == 50
    assert _names(table) == ["pk", "state", "actions"]
    assert tuple(table._order_by) == ("state",)
    assert table._ordering_applied is True
    user.event_preferences_cache.clear()
    assert user.get_event_preferences(event).get("tables._Table.ordering") == [
        "state", "deleted_q"]

@pytest.mark.parametrize(
    "path, visible",
    [
        ("/?print=title&print=xxx", ["pk", "title", "actions"]),
        ("/?print=", ["pk", "state", "actions"]),
    ],
    ids=["U093-BB-05", "U093-BB-06"],
)
def test_configure_print(event, path, visible):
    user = UserFactory()
    table, _ = _configure(
        event, user, path=path, headers={"HX-Pretalx-Print": "1"},
        prefs={"columns": ["state"]},
    )
    assert _names(table) == visible
