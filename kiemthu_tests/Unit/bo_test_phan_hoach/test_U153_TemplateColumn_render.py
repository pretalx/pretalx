# U153 (TemplateColumn.render) — Bộ test Phân hoạch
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


def _order(col):
    return tuple(str(o) for o in col.order_by) if col.order_by else ()

LOWER_TITLE = Lower("title")

NESTED = Lower(Upper("title"))

class _Track:
    color = "#f00"

    def __str__(self):
        return "Web"

BOUND = SimpleNamespace(default=None)

ROW = SimpleNamespace(row_counter=0)

def _record(pk=1):
    urls = SimpleNamespace(edit="/e/1", delete="/d/1", send="/s/1")
    return SimpleNamespace(pk=pk, urls=urls)

def _table(**kwargs):
    kwargs.setdefault("has_update_permission", True)
    kwargs.setdefault("has_delete_permission", True)
    kwargs.setdefault("context", {})
    return SimpleNamespace(**kwargs)

def _answer(variant, **kwargs):
    kwargs.setdefault("answer", None)
    kwargs.setdefault("answer_string", "")
    return SimpleNamespace(question=SimpleNamespace(variant=variant), **kwargs)

def _value(answer, event=None):
    table = SimpleNamespace(get_answer_for_question=lambda r, q: answer, event=event)
    return QuestionColumn(question=SimpleNamespace(id=1)).value(object(), table)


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
