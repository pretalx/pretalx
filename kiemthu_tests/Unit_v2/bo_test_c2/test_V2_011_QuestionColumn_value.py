# U027 (QuestionColumn.value) — Bộ test Hộp trắng (C2)
import datetime as dt
from decimal import Decimal
from types import SimpleNamespace
import pytest
from django.db.models import F
from django.db.models.functions import Lower
from django.template import Context, Template
from django.utils import timezone as dj_timezone
from pretalx.common.tables import columns
from pretalx.submission.enums import QuestionTarget


pytestmark = pytest.mark.unit

class _BaseColumn:
    def __init__(self, *args, order_by=None, **kwargs):
        self.super_order_by = order_by
        self.super_kwargs = kwargs

class _FunctionOrderColumn(columns.FunctionOrderMixin, _BaseColumn):
    pass


def test_question_column_value_variants(monkeypatch):
    monkeypatch.setattr(columns, "get_base_url", lambda event: "https://example.com")
    tz = dt.timezone(dt.timedelta(hours=2))
    event = SimpleNamespace(tz=tz)
    question = SimpleNamespace(id=7)
    col = columns.QuestionColumn(question=question)

    def eval_answer(answer):
        table = SimpleNamespace(
            event=event,
            get_answer_for_question=lambda record, qid: answer,
        )
        return col.value(SimpleNamespace(), table)

    assert eval_answer(None) is None

    mc_answer = SimpleNamespace(
        question=SimpleNamespace(variant="multiple_choice"),
        options=SimpleNamespace(
            all=lambda: [SimpleNamespace(answer="A"), SimpleNamespace(answer="B")]
        ),
    )
    assert eval_answer(mc_answer) == ["A", "B"]

    bool_answer = SimpleNamespace(
        question=SimpleNamespace(variant="boolean"),
        boolean_answer=True,
    )
    assert eval_answer(bool_answer) is True

    file_empty = SimpleNamespace(
        question=SimpleNamespace(variant="file"),
        answer_file=None,
    )
    assert eval_answer(file_empty) is None

    file_present = SimpleNamespace(
        question=SimpleNamespace(variant="file"),
        answer_file=SimpleNamespace(url="/media/a.pdf"),
    )
    assert eval_answer(file_present) == "https://example.com/media/a.pdf"

    bad_date = SimpleNamespace(
        question=SimpleNamespace(variant="date"),
        answer="not-a-date",
        answer_string="fallback",
    )
    assert eval_answer(bad_date) == "fallback"

    good_date = SimpleNamespace(
        question=SimpleNamespace(variant="date"),
        answer="2025-05-01T12:30:00",
        answer_string="",
    )
    assert eval_answer(good_date) == dt.date(2025, 5, 1)

    naive_dt = SimpleNamespace(
        question=SimpleNamespace(variant="datetime"),
        answer="2025-05-01T12:30:00",
        answer_string="",
    )
    assert eval_answer(naive_dt) == dt.datetime(2025, 5, 1, 12, 30, tzinfo=tz)

    aware_dt = SimpleNamespace(
        question=SimpleNamespace(variant="datetime"),
        answer="2025-05-01T12:30:00+00:00",
        answer_string="",
    )
    assert eval_answer(aware_dt) == dt.datetime(
        2025, 5, 1, 12, 30, tzinfo=dt.timezone.utc
    )

    good_num = SimpleNamespace(
        question=SimpleNamespace(variant="number"),
        answer="12.5",
        answer_string="12.5",
    )
    assert eval_answer(good_num) == Decimal("12.5")

    bad_num = SimpleNamespace(
        question=SimpleNamespace(variant="number"),
        answer="nope",
        answer_string="nope",
    )
    assert eval_answer(bad_num) == "nope"

    inf_num = SimpleNamespace(
        question=SimpleNamespace(variant="number"),
        answer="Infinity",
        answer_string="",
    )
    assert eval_answer(inf_num) is None

    text_answer = SimpleNamespace(
        question=SimpleNamespace(variant="text"),
        answer_string="hello",
    )
    assert eval_answer(text_answer) == "hello"
