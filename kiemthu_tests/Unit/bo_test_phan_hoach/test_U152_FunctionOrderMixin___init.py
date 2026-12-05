# U152 (FunctionOrderMixin.__init__) — Bộ test Phân hoạch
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


@pytest.mark.parametrize('order_by, lookup, plain', [(None, {}, ()), ({'title': LOWER_TITLE}, {'title': LOWER_TITLE}, ('title',)), ('name', {}, ('name',)), (('name', 'title'), {}, ('name', 'title')), (['name', LOWER_TITLE], {'title': LOWER_TITLE}, ('name', 'title')), ([NESTED], {'title': NESTED}, ('title',))], ids=['U152-BB-01', 'U152-BB-02', 'U152-BB-03', 'U152-BB-04', 'U152-BB-05', 'U152-BB-06'])
def test_function_order_init(order_by, lookup, plain):
    col = SortableColumn(order_by=order_by)
    assert col.order_function_lookup == lookup
    assert _order(col) == plain


@pytest.mark.xfail(reason="NGHI LỖI: F('title') gây AttributeError (không có source_expressions)", strict=True)
def test_U152_BB_07():
    col = SortableColumn(order_by=[F("title")])
    assert "title" in col.order_function_lookup
