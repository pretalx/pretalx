# U333 (QuestionColumn.apply_custom_ordering) — Bộ test Phân hoạch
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
