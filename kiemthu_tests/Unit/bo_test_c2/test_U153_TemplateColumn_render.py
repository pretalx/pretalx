# U153 (TemplateColumn.render) — Bộ test Hộp trắng (C2)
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


def test_template_column_render_inline_template_with_dict_context_and_callable():
    col = columns.TemplateColumn(
        template_code="{{ custom }}-{{ fn }}-{{ item.name }}-{{ value }}-{{ row_counter }}",
        template_context={
            "custom": "hi",
            "fn": lambda record, table: f"{record.name}:{table.tag}",
        },
        context_object_name="item",
        extra_context={"extra": "ok"},
    )
    table = SimpleNamespace(context={"existing": 1}, tag="T")
    record = SimpleNamespace(name="Alice")
    bound_column = SimpleNamespace(default="def")
    bound_row = SimpleNamespace(row_counter=3)

    rendered = col.render(
        record=record,
        table=table,
        value="V",
        bound_column=bound_column,
        bound_row=bound_row,
    )

    assert rendered == "hi-Alice:T-Alice-V-3"


def test_template_column_render_cached_template_and_empty_placeholder(monkeypatch):
    monkeypatch.setattr(
        columns,
        "_cached_template",
        lambda name: SimpleNamespace(template=Template("   ")),
    )
    col = columns.TemplateColumn(template_name="dummy.html", placeholder="EMPTY")
    ctx = Context()
    ctx.autoescape = False
    table = SimpleNamespace(context=ctx)
    bound_column = SimpleNamespace(default="def")
    bound_row = SimpleNamespace(row_counter=0)

    rendered = col.render(
        record=SimpleNamespace(),
        table=table,
        value="V",
        bound_column=bound_column,
        bound_row=bound_row,
    )

    assert rendered == "EMPTY"
    assert ctx.autoescape is False
