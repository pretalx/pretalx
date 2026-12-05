# U332 (ColourColumn.value) — Bộ test Hộp trắng (C2)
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


def test_colour_column_value_with_and_without_color_attr():
    class _Colored:
        color = "#ff0000"

        def __str__(self):
            return "Red"

    col = columns.ColourColumn()

    assert col.value(_Colored()) == "Red"
    assert col.value("plain") == "plain"
