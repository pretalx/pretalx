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


# ---------- U136: QuestionColumnMixin._load_all_answers ----------


@pytest.fixture
def qsetup(db):
    event = EventFactory()
    q1, q2 = QuestionFactory(event=event), QuestionFactory(event=event)
    return event, q1, q2


def _qtable(event, questions, subs):
    qs = Submission.objects.filter(pk__in=[s.pk for s in subs]).order_by("pk")
    return _t(qs, cls=_QTable, event=event, questions=questions)


def test_U136_BB_01(qsetup):
    event, q1, _ = qsetup
    subs = [SubmissionFactory(event=event) for _ in range(3)]
    answers = [AnswerFactory(question=q1, submission=s) for s in subs]
    table = _qtable(event, [q1], subs)
    table._load_all_answers()
    assert table._answers_cache == {
        s.pk: {q1.id: a} for s, a in zip(subs, answers, strict=True)
    }


def test_U136_BB_02(qsetup):
    event, q1, _ = qsetup
    s2 = SubmissionFactory(event=event)
    table = _qtable(event, [q1], [s2])
    table._load_all_answers()
    assert table._answers_cache == {}


def test_U136_BB_03(qsetup):
    event, q1, q2 = qsetup
    s1 = SubmissionFactory(event=event)
    a1 = AnswerFactory(question=q1, submission=s1)
    a2 = AnswerFactory(question=q2, submission=s1)
    table = _qtable(event, [q1, q2], [s1])
    table._load_all_answers()
    assert table._answers_cache == {s1.pk: {q1.id: a1, q2.id: a2}}


def test_U136_BB_04(qsetup):
    event, q1, _ = qsetup
    s1 = SubmissionFactory(event=event)
    AnswerFactory(question=q1, submission=s1)
    table = _qtable(event, [q1], [s1])
    table.columns.hide(f"question_{q1.id}")
    table._load_all_answers()
    assert table._answers_cache == {}


def test_U136_BB_05(qsetup, mocker):
    event, q1, _ = qsetup
    answer_model = mocker.patch("pretalx.common.tables.table.Answer")
    table = _qtable(event, [q1], [])
    table._load_all_answers()
    assert table._answers_cache == {}
    answer_model.objects.filter.assert_not_called()


def test_U136_BB_06(qsetup):
    event, q1, _ = qsetup
    s1 = SubmissionFactory(event=event)
    a1 = AnswerFactory(question=q1, submission=s1)
    table = _qtable(event, [q1], [s1])
    table._load_all_answers()
    assert table._answers_cache == {s1.pk: {q1.id: a1}}


# ---------- U137: PretalxTable.has_event_permission ----------


@pytest.fixture
def event(db):
    return EventFactory()


@pytest.mark.parametrize(
    "perm, expected",
    [("event.update_event", True), (None, False)],
    ids=["U137-BB-01", "U137-BB-04"],
)
def test_has_event_permission_orga(event, perm, expected):
    user = make_orga_user(event, can_change_event_settings=True)
    assert _t(event=event, user=user).has_event_permission(perm) is expected


def test_U137_BB_03(event, mocker):
    user = make_orga_user(event, can_change_event_settings=True)
    table = _t(event=event, user=user)
    # rule thật của submission.update_submission cần object Submission -> mock has_perm
    user.has_perm = mocker.Mock(return_value=True)
    assert table.has_event_permission("update") is True
    user.has_perm.assert_called_once_with("submission.update_submission", event)


def test_U137_BB_02(event):
    user = make_orga_user(event, is_reviewer=True, can_change_submissions=False)
    assert _t(event=event, user=user).has_event_permission("event.update_event") is False


def test_U137_BB_05(event):
    user = make_orga_user(event, can_change_event_settings=True)
    assert _t(event=None, user=user).has_event_permission("update") is False


@pytest.mark.parametrize(
    "user", [None, AnonymousUser()], ids=["U137-BB-06", "U137-BB-07"]
)
def test_has_event_permission_no_user(event, user):
    assert _t(event=event, user=user).has_event_permission("update") is False


@pytest.mark.parametrize(
    "meta", [SimpleNamespace(), SimpleNamespace(model=object)],
    ids=["U137-BB-08", "U137-BB-09"],
)
def test_has_event_permission_no_model(event, meta):
    user = make_orga_user(event, can_change_event_settings=True)
    table = _t(event=event, user=user)
    table.Meta = meta
    assert table.has_event_permission("update") is False


# ---------- U233: PretalxTable.export_columns ----------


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


# ---------- U138: PretalxTable.as_values ----------


def _rec(pk, title, state="submitted", code=None):
    return SimpleNamespace(pk=pk, title=title, state=state, code=code)


def _str_rows(rows):
    return [[str(v) if not isinstance(v, int) else v for v in row] for row in rows]


def test_U138_BB_01():
    data = [_rec(i, f"T{i}", code=f"A{i}") for i in (1, 2, 3)]
    rows = _str_rows(_t(data).as_values())
    assert rows == [
        ["ID", "Title", "State"],
        *[[f"A{i}", f"T{i}", "submitted"] for i in (1, 2, 3)],
    ]


def test_U138_BB_02():
    rows = _str_rows(_t([_rec(9, "T")]).as_values(exclude_columns=["state"]))
    assert rows == [["ID", "Title"], [9, "T"]]


def test_U138_BB_03():
    assert _str_rows(_t([]).as_values()) == [["ID", "Title", "State"]]


@pytest.mark.django_db
def test_U138_BB_04():
    sub = SubmissionFactory(code="ABC", title="T")
    rows = _str_rows(_t(Submission.objects.filter(pk=sub.pk)).as_values())
    assert rows == [["ID", "Title", "State"], ["ABC", "T", sub.state]]


# ---------- U208: PretalxTable._reflect_data_ordering ----------

_SENTINEL = OrderByTuple(("state",))


def test_U208_BB_01():
    table = _t([_rec(1, "a")])
    table._order_by = _SENTINEL
    table._reflect_data_ordering()
    assert table._order_by is _SENTINEL


@pytest.mark.django_db
def test_U208_BB_02():
    table = _t(Submission.objects.order_by("title", "pk"))
    table.data.data = Submission.objects.order_by("title", "pk")
    table._order_by = None
    table._reflect_data_ordering()
    assert table._order_by == OrderByTuple(("title",))


@pytest.mark.django_db
@pytest.mark.parametrize(
    "ordering",
    [("pk", "title"), ("unknown", "pk"), (), ("pk",)],
    ids=["U208-BB-03", "U208-BB-04", "U208-BB-05", "U208-BB-06"],
)
def test_reflect_data_ordering_unchanged(ordering, mocker):
    table = _t(Submission.objects.all())
    table.data.data = SimpleNamespace(query=SimpleNamespace(order_by=ordering))
    table._order_by = _SENTINEL
    table._reflect_data_ordering()
    assert table._order_by is _SENTINEL


# ---------- U090: PretalxTable.order_by (setter) ----------


def _applied(old, extra=None):
    table = _t(extra=extra)
    table._ordering_applied = True
    table._order_by = OrderByTuple(old)
    return table


def test_U090_BB_01():
    table = _t([_rec(1, "b"), _rec(2, "a")])
    table.order_by = "title"
    assert [row.record.title for row in table.rows] == ["a", "b"]


def _letters(names):
    return [(n, tables.Column()) for n in names]


@pytest.mark.parametrize(
    "old, value, extra, expected",
    [
        (("a", "b", "c"), "title,-state", None, ("title", "-state")),
        (("state", "-track"), ["-title"], None, ("-title", "-track")),
        (("state",), None, None, ()),
        (("state",), ["x", "title"], None, ("title",)),
        (("state",), ["actions", "title"], None, ("title",)),
        (("state", "-track"), "-title", None, ("-title", "-track")),
        (tuple("abcde"), "f", "f", ("f", "b", "c", "d", "e")),
        (("state",), "title", None, ("title",)),
        (tuple("abcdef"), "g", "g", ("g", "b", "c", "d", "e")),
    ],
    ids=[f"U090-BB-{i:02d}" for i in range(2, 11)],
)
def test_order_by_setter_applied(old, value, extra, expected):
    table = _applied(old, extra=_letters(extra) if extra else None)
    table.order_by = value
    assert tuple(table._order_by) == expected


# ---------- U234: PretalxTable.current_ordering ----------


@pytest.mark.parametrize(
    "order_by, expected",
    [
        (("title", "state"), [{"column": "title", "direction": "asc"},
                              {"column": "state", "direction": "asc"}]),
        (("-state",), [{"column": "state", "direction": "desc"}]),
        ((), []),
        (("title",), [{"column": "title", "direction": "asc"}]),
        (("-state", "title"), [{"column": "state", "direction": "desc"},
                               {"column": "title", "direction": "asc"}]),
    ],
    ids=[f"U234-BB-{i:02d}" for i in range(1, 6)],
)
def test_current_ordering(order_by, expected):
    table = _t()
    table._order_by = OrderByTuple(order_by)
    assert table.current_ordering == expected


# ---------- U091: PretalxTable._set_columns ----------


def test_U091_BB_01():
    table = _t()
    table.export_columns  # noqa: B018
    table._set_columns(["state", "title"])
    assert _names(table) == ["pk", "state", "title", "actions"]
    assert list(table.sequence) == ["pk", "state", "title", "actions"]
    assert "export_columns" not in table.__dict__


def test_U091_BB_02():
    table = _t(extra=[("abstract", Column(export_only=True))], for_export=True)
    table._set_columns(["abstract"])
    assert table.columns["abstract"].visible
    assert list(table.sequence)[:2] == ["pk", "abstract"]


def test_U091_BB_03():
    table = _t(cls=_Plain)
    table._set_columns(["title"])
    assert list(table.sequence) == ["title", "state"]


def test_U091_BB_04():
    table = _t()
    table._set_columns(["state", "zzz"])
    assert _names(table) == ["pk", "state", "actions"]
    assert list(table.sequence) == ["pk", "state", "title", "actions"]


def test_U091_BB_05():
    table = _t(extra=[("abstract", Column(export_only=True))])
    table._set_columns(["abstract", "title"])
    assert not table.columns["abstract"].visible


@pytest.mark.parametrize(
    "selected, visible, sequence",
    [
        ([], ["pk", "actions"], ["pk", "title", "state", "actions"]),
        (["state"], ["pk", "state", "actions"], ["pk", "state", "title", "actions"]),
    ],
    ids=["U091-BB-06", "U091-BB-07"],
)
def test_set_columns_basic(selected, visible, sequence):
    table = _t()
    table._set_columns(selected)
    assert _names(table) == visible
    assert list(table.sequence) == sequence


# ---------- U186: PretalxTable._validate_ordering ----------


@pytest.mark.parametrize(
    "ordering, expected",
    [
        (["state", "-title"], ["state", "-title"]),
        (["unknown", "title"], ["title"]),
        (["pk", "title"], ["title"]),
        (["title", "-title", "state"], ["title", "state"]),
        (["unknown", "pk", "actions"], None),
        (["-title"], ["-title"]),
        (["title", "-state"], ["title", "-state"]),
    ],
    ids=["U186-BB-01", "U186-BB-03", "U186-BB-04", "U186-BB-05",
         "U186-BB-06", "U186-BB-07", "U186-BB-08"],
)
def test_validate_ordering(ordering, expected):
    assert _t()._validate_ordering(ordering) == expected


def test_U186_BB_02():
    table = _t()
    assert table._validate_ordering([]) == []
    assert table._validate_ordering(None) is None


# ---------- U033: PretalxTable._apply_ordering ----------


@pytest.fixture
def subs_qs(db):
    return Submission.objects.all()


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


# ---------- U209: PretalxTable._is_model_field ----------


@pytest.mark.parametrize(
    "name, expected", [("title", True), ("not_a_field", False)],
    ids=["U209-BB-01", "U209-BB-02"],
)
def test_is_model_field(name, expected):
    assert _t()._is_model_field(name) is expected


def test_U209_BB_03():
    assert _t(cls=_Plain)._is_model_field("title") is False


def test_U209_BB_04():
    table = _t()
    table.Meta = SimpleNamespace()
    assert table._is_model_field("title") is False


# ---------- U092: PretalxTable._merge_ordering ----------


@pytest.mark.parametrize(
    "new, saved, expected",
    [
        (["a"], None, ["a"]),
        (["a", "b"], ["c"], ["a", "b"]),
        (None, ["a", "b"], []),
        ([""], ["a", "b"], []),
        (["x"], list("abcde"), ["x", "b", "c", "d", "e"]),
        (["a"], ["b"], ["a"]),
        (["-a"], ["b", "c"], ["-a", "c"]),
        (["a", "b"], ["c", "d"], ["a", "b"]),
        (["x"], list("abcdef"), ["x", "b", "c", "d", "e"]),
        (list("abcdef"), ["x", "y"], list("abcde")),
    ],
    ids=[f"U092-BB-{i:02d}" for i in range(1, 11)],
)
def test_merge_ordering(new, saved, expected):
    assert _t()._merge_ordering(new, saved) == expected


@pytest.mark.xfail(
    reason="NGHI LỖI: nhánh saved rỗng không áp MAX_SORT_LEVELS", strict=True
)
def test_U092_BB_11():
    assert _t()._merge_ordering(list("abcdef"), []) == list("abcde")


# ---------- U093: PretalxTable.configure ----------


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
