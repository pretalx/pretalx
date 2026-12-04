import datetime as dt
from decimal import Decimal
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pytest
from django.db.models import F
from django.db.models.functions import Lower, Upper
from django.template import Context

from pretalx.common.tables.columns import (
    ActionsColumn,
    ColourColumn,
    QuestionColumn,
    SortableColumn,
    TemplateColumn,
)
from pretalx.person.models import User
from pretalx.submission.models import Review, Submission

# ---------- U152: FunctionOrderMixin.__init__ ----------


def _order(col):
    return tuple(str(o) for o in col.order_by) if col.order_by else ()


LOWER_TITLE = Lower("title")
NESTED = Lower(Upper("title"))


@pytest.mark.parametrize(
    "order_by, lookup, plain",
    [
        (None, {}, ()),
        ({"title": LOWER_TITLE}, {"title": LOWER_TITLE}, ("title",)),
        ("name", {}, ("name",)),
        (("name", "title"), {}, ("name", "title")),
        (["name", LOWER_TITLE], {"title": LOWER_TITLE}, ("name", "title")),
        ([NESTED], {"title": NESTED}, ("title",)),
        ([], {}, ()),
        (["name"], {}, ("name",)),
    ],
    ids=[
        "U152-BB-01",
        "U152-BB-02",
        "U152-BB-03",
        "U152-BB-04",
        "U152-BB-05",
        "U152-BB-06",
        "U152-BB-08",
        "U152-BB-09",
    ],
)
def test_function_order_init(order_by, lookup, plain):
    col = SortableColumn(order_by=order_by)
    assert col.order_function_lookup == lookup
    assert _order(col) == plain


@pytest.mark.xfail(reason="NGHI LỖI: F('title') gây AttributeError (không có source_expressions)", strict=True)
def test_U152_BB_07():
    col = SortableColumn(order_by=[F("title")])
    assert "title" in col.order_function_lookup


# ---------- U332: ColourColumn.value ----------


class _Track:
    color = "#f00"

    def __str__(self):
        return "Web"


@pytest.mark.parametrize(
    "value, expected",
    [(_Track(), "Web"), ("#00ff00", "#00ff00"), (None, None)],
    ids=["U332-BB-01", "U332-BB-02", "U332-BB-03"],
)
def test_colour_column_value(value, expected):
    assert ColourColumn().value(value) == expected


# ---------- U153: TemplateColumn.render ----------

BOUND = SimpleNamespace(default=None)
ROW = SimpleNamespace(row_counter=0)


def test_U153_BB_01():
    col = TemplateColumn(template_code="{{ record.title }}")
    record = SimpleNamespace(title="Talk")
    assert col.render(record, SimpleNamespace(), None, BOUND, bound_row=ROW) == "Talk"


def test_U153_BB_02():
    context = Context({"request": object()}, autoescape=False)
    table = SimpleNamespace(context=context)
    col = TemplateColumn(
        template_code="{{ a }}:{{ sub.title }}",
        template_context={"a": "X"},
        context_object_name="sub",
    )
    result = col.render(SimpleNamespace(title="<b>"), table, None, BOUND, bound_row=ROW)
    assert result == "X:&lt;b&gt;"
    assert context.autoescape is False


def test_U153_BB_03():
    data = {"x": 1}
    table = SimpleNamespace(context=data)
    col = TemplateColumn(
        template_code="{{ x }}-{{ b }}", template_context={"b": lambda r, t: r.pk}
    )
    assert col.render(SimpleNamespace(pk=7), table, None, BOUND, bound_row=ROW) == "1-7"
    assert "table" in data


def test_U153_BB_04(mocker):
    cached = mocker.patch("pretalx.common.tables.columns._cached_template")
    cached.return_value.template.render.return_value = "RENDERED"
    col = TemplateColumn(template_name="common/question_answer.html")
    result = col.render(SimpleNamespace(), SimpleNamespace(), None, BOUND, bound_row=ROW)
    assert result == "RENDERED"
    cached.assert_called_once_with("common/question_answer.html")
    assert isinstance(cached.return_value.template.render.call_args.args[0], Context)


def test_U153_BB_05():
    col = TemplateColumn(template_code="   ")
    assert col.render(SimpleNamespace(), SimpleNamespace(), None, BOUND, bound_row=ROW) == "&mdash;"


def test_U153_BB_06():
    col = TemplateColumn(template_code="{{ record }}")
    with pytest.raises(KeyError, match="bound_row"):
        col.render(SimpleNamespace(), SimpleNamespace(), None, BOUND)


# ---------- U154: ActionsColumn._render_button ----------


@pytest.mark.parametrize(
    "action, url, label, expected",
    [
        (
            {"color": "info", "title": "Edit", "icon": "edit"},
            "/e/1",
            "Sửa",
            '<a href="/e/1" class="btn btn-sm btn-info" title="Edit">'
            '<i class="fa fa-edit"></i>Sửa</a>',
        ),
        (
            {"title": "Copy", "icon": "copy", "extra_class": "copyable-text"},
            None,
            None,
            '<button type="button" class="table-action copyable-text" aria-label="Copy" '
            'data-toggle="tooltip" data-tooltip="Copy" data-placement="left">'
            '<i class="fa fa-copy"></i></button>',
        ),
        ({"dialog": True}, "/d", None, '<a href="/d" class="table-action" data-confirm-dialog></a>'),
    ],
    ids=["U154-BB-01", "U154-BB-02", "U154-BB-03"],
)
def test_render_button(action, url, label, expected):
    assert ActionsColumn(actions={})._render_button(action, None, url, label) == expected


@pytest.mark.xfail(reason="NGHI LỖI: thiếu 'color' gây KeyError khi có label", strict=True)
def test_U154_BB_04():
    html = ActionsColumn(actions={})._render_button({"title": "X"}, None, None, "X")
    assert "btn" in html


# ---------- U047: ActionsColumn.render ----------


def _record(pk=1):
    urls = SimpleNamespace(edit="/e/1", delete="/d/1", send="/s/1")
    return SimpleNamespace(pk=pk, urls=urls)


def _table(**kwargs):
    kwargs.setdefault("has_update_permission", True)
    kwargs.setdefault("has_delete_permission", True)
    kwargs.setdefault("context", {})
    return SimpleNamespace(**kwargs)


def test_U047_BB_01():
    html = ActionsColumn(actions={"edit": {}}).render(_record(), _table())
    assert html.startswith('<div class="action-column">')
    assert '<a href="/e/1"' in html
    assert "fa-edit" in html
    assert "Edit" in html
    assert "dropdown" in html


@pytest.mark.parametrize(
    "actions, record",
    [({}, _record()), ({"edit": {}}, _record(pk=None))],
    ids=["U047-BB-02", "U047-BB-09"],
)
def test_actions_render_empty(actions, record):
    assert ActionsColumn(actions=actions).render(record, _table()) == ""


def test_U047_BB_03():
    html = ActionsColumn(actions={"edit": {}}).render(
        _record(), _table(has_update_permission=False)
    )
    assert html == '<div class="action-column"></div>'


def test_U047_BB_04(mocker):
    user = mocker.Mock()
    user.has_perm.return_value = True
    table = SimpleNamespace(user=user)
    action = {
        "permission": "update",
        "condition": lambda r: True,
        "title": "Edit",
        "icon": "edit",
        "url": "urls.edit",
    }
    record = _record()
    html = ActionsColumn(actions={"edit": action}).render(record, table)
    assert html.startswith('<div class="action-column">')
    assert '<a href="/e/1"' in html
    assert "fa-edit" in html
    assert "Edit" in html
    user.has_perm.assert_called_with("update", record)


def test_U047_BB_05():
    html = ActionsColumn(actions={"edit": {"condition": lambda r: False}}).render(
        _record(), _table()
    )
    assert "/e/1" not in html


def test_U047_BB_06():
    request = SimpleNamespace(get_full_path=lambda: "/orga/x?page=2", user=None)
    col = ActionsColumn(actions={"edit": {}, "delete": {}})
    html = col.render(_record(), _table(context={"request": request}))
    edit_pos = html.index("Edit", html.index("dropdown"))
    hr_pos = html.index("<hr>")
    delete_pos = html.index('href="/d/1?next=/orga/x%3Fpage%3D2"')
    assert edit_pos < hr_pos < delete_pos
    assert "Delete" in html
    assert "btn-danger" not in html


def test_U047_BB_07(mocker):
    col = ActionsColumn(actions={"send": {"as_button": False, "title": "Send"}})
    button = mocker.spy(col, "_render_button")
    html = col.render(_record(), _table())
    assert button.call_count == 0
    assert "Send" in html


def test_U047_BB_08(mocker):
    col = ActionsColumn(actions={"edit": {"in_menu": False}})
    menu = mocker.spy(col, "render_component")
    html = col.render(_record(), _table())
    assert menu.call_count == 0
    assert '<a href="/e/1"' in html


@pytest.mark.xfail(reason="NGHI LỖI: table.context=None gây AttributeError", strict=True)
def test_U047_BB_10():
    html = ActionsColumn(actions={"edit": {}}).render(_record(), _table(context=None))
    assert html.startswith('<div class="action-column">')


# ---------- U333: QuestionColumn.apply_custom_ordering ----------


@pytest.mark.parametrize(
    "target, model, descending, field, key",
    [
        ("submission", Submission, False, "submission_id", "_question_4_answer"),
        ("speaker", User, True, "speaker_id", "-_question_4_answer"),
        ("reviewer", Review, False, "review_id", "_question_4_answer"),
    ],
    ids=["U333-BB-01", "U333-BB-02", "U333-BB-03"],
)
def test_apply_custom_ordering(target, model, descending, field, key):
    col = QuestionColumn(question=SimpleNamespace(id=4, target=target))
    queryset, keys = col.apply_custom_ordering(model.objects.all(), descending)
    assert keys == [key]
    assert "_question_4_answer" in queryset.query.annotations
    sql = str(queryset.query)
    assert f'"{field}"' in sql
    assert '"question_id" = 4' in sql


# ---------- U027: QuestionColumn.value ----------


def _answer(variant, **kwargs):
    kwargs.setdefault("answer", None)
    kwargs.setdefault("answer_string", "")
    return SimpleNamespace(question=SimpleNamespace(variant=variant), **kwargs)


def _value(answer, event=None):
    table = SimpleNamespace(get_answer_for_question=lambda r, q: answer, event=event)
    return QuestionColumn(question=SimpleNamespace(id=1)).value(object(), table)


def test_U027_BB_01():
    assert _value(None) is None


def test_U027_BB_02():
    options = [SimpleNamespace(answer="A"), SimpleNamespace(answer="B")]
    answer = _answer("multiple_choice", options=SimpleNamespace(all=lambda: options))
    assert _value(answer) == ["A", "B"]


def test_U027_BB_03():
    assert _value(_answer("boolean", boolean_answer=True)) is True


def test_U027_BB_04(mocker):
    mocker.patch("pretalx.common.tables.columns.get_base_url", return_value="https://x.org")
    answer = _answer("file", answer_file=SimpleNamespace(url="/media/a.pdf"))
    assert _value(answer, event=object()) == "https://x.org/media/a.pdf"


def test_U027_BB_05():
    assert _value(_answer("file", answer_file=None)) is None


def test_U027_BB_06():
    assert _value(_answer("date", answer="2024-05-01")) == dt.date(2024, 5, 1)


def test_U027_BB_07():
    tz = ZoneInfo("Europe/Berlin")
    result = _value(_answer("datetime", answer="2024-05-01T10:00:00"), SimpleNamespace(tz=tz))
    assert result == dt.datetime(2024, 5, 1, 10, 0, tzinfo=tz)
    assert result.tzinfo is tz


@pytest.mark.parametrize(
    "variant, answer, answer_string, expected",
    [
        ("number", "12.5", "12.5", Decimal("12.5")),
        ("text", "Xin chào", "Xin chào", "Xin chào"),
        ("text", "", "", None),
        ("date", "abc", "abc", "abc"),
        ("number", "abc", "abc", "abc"),
        ("number", "NaN", "NaN", "NaN"),
    ],
    ids=[
        "U027-BB-08",
        "U027-BB-09",
        "U027-BB-10",
        "U027-BB-11",
        "U027-BB-12",
        "U027-BB-13",
    ],
)
def test_question_value_scalar(variant, answer, answer_string, expected):
    result = _value(_answer(variant, answer=answer, answer_string=answer_string))
    assert result == expected
    assert type(result) is type(expected)


@pytest.mark.xfail(reason="NGHI LỖI: Decimal(None) gây TypeError (chỉ bắt InvalidOperation)", strict=True)
def test_U027_BB_14():
    assert _value(_answer("number", answer=None)) is None
