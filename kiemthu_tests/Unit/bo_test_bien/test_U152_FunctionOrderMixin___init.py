# U152 (FunctionOrderMixin.__init__) — Bộ test Biên & Cận biên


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


@pytest.mark.parametrize('order_by, lookup, plain', [([], {}, ()), (['name'], {}, ('name',))], ids=['U152-BB-08', 'U152-BB-09'])
def test_function_order_init(order_by, lookup, plain):
    col = SortableColumn(order_by=order_by)
    assert col.order_function_lookup == lookup
    assert _order(col) == plain
