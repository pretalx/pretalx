"""V2-011 (QuestionColumn.value) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, record, table] → answer, Input [self, record, table] → variant, answer_file (file), Input [self, record, table] → answer.answer (date/datetime), Input [self, record, table] → answer.answer (number), answer_string
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
