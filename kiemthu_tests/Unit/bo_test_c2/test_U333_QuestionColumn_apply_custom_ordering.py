# U333 (QuestionColumn.apply_custom_ordering) — Bộ test Hộp trắng (C2)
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


@pytest.mark.parametrize("is_descending", (False, True))
def test_question_column_apply_custom_ordering(monkeypatch, is_descending):
    class _DummyQuery:
        def __init__(self):
            self.annotations = None

        def annotate(self, **kwargs):
            self.annotations = kwargs
            return self

    class _DummyManager:
        def filter(self, **kwargs):
            self.filter_kwargs = kwargs
            return self

        def values(self, *fields):
            return self

        def __getitem__(self, item):
            return self

    monkeypatch.setattr(
        columns,
        "Answer",
        SimpleNamespace(objects=_DummyManager()),
    )
    monkeypatch.setattr(columns, "Subquery", lambda q: ("subquery", q))
    question = SimpleNamespace(id=42, target=QuestionTarget.SUBMISSION)
    col = columns.QuestionColumn(question=question)
    qs = _DummyQuery()

    result_qs, order_keys = col.apply_custom_ordering(qs, is_descending)

    assert result_qs is qs
    assert "_question_42_answer" in qs.annotations
    expected_key = "-_question_42_answer" if is_descending else "_question_42_answer"
    assert order_keys == [expected_key]
