# U154 (ActionsColumn._render_button) — Bộ test Phân hoạch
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
