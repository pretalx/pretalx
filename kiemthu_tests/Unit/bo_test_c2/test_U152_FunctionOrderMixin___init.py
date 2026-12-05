# U152 (FunctionOrderMixin.__init__) — Bộ test Hộp trắng (C2)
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


def test_function_order_mixin_init_with_dict():
    expr = Lower(F("name"))
    col = _FunctionOrderColumn(order_by={"name": expr})

    assert col.order_function_lookup == {"name": expr}
    assert col.super_order_by == ["name"]


def test_function_order_mixin_init_with_none():
    col = _FunctionOrderColumn(order_by=None)

    assert col.order_function_lookup == {}
    assert col.super_order_by is None


def test_function_order_mixin_init_with_single_string_and_expressions():
    col_single = _FunctionOrderColumn(order_by="title")
    assert col_single.order_function_lookup == {}
    assert col_single.super_order_by == ["title"]

    expr = Lower(Lower(F("speaker")))
    plain_expr = SimpleNamespace(source_expressions=[F("code")])
    col_mixed = _FunctionOrderColumn(order_by=("title", expr, plain_expr))

    assert col_mixed.order_function_lookup == {
        "speaker": expr,
        "code": plain_expr,
    }
    assert col_mixed.super_order_by == ["title", "speaker", "code"]
