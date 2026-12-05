# U154 (ActionsColumn._render_button) — Bộ test Hộp trắng (C2)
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


def test_actions_column_render_button_variants():
    col = columns.ActionsColumn(actions={})
    record = SimpleNamespace(pk=1)

    btn_full = col._render_button(
        {"color": "primary", "title": "Edit <item>", "icon": "pencil"},
        record,
        url=None,
        label="Edit & Save",
    )
    assert '<button type="button" class="btn btn-sm btn-primary"' in btn_full
    assert 'title="Edit &lt;item&gt;"' in btn_full
    assert '<i class="fa fa-pencil"></i>Edit &amp; Save</button>' in btn_full

    link_icon_only = col._render_button(
        {"color": "info", "title": "View"},
        record,
        url="/items/1?a=1&b=2",
        label=None,
    )
    assert '<a href="/items/1?a=1&amp;b=2" class="table-action"' in link_icon_only
    assert 'aria-label="View" data-toggle="tooltip" data-tooltip="View"' in link_icon_only
    assert link_icon_only.endswith("></a>")

    link_no_title = col._render_button(
        {"color": "secondary"},
        record,
        url="/items/1",
        label="Go",
    )
    assert 'title=' not in link_no_title
    assert ">Go</a>" in link_no_title
