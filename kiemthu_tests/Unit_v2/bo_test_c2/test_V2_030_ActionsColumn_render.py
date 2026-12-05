# U047 (ActionsColumn.render) — Bộ test Hộp trắng (C2)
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


def test_actions_column_render_empty_and_no_pk():
    empty_col = columns.ActionsColumn(actions={})
    assert empty_col.render(SimpleNamespace(pk=1), SimpleNamespace()) == ""

    col = columns.ActionsColumn(actions={"view": {"url": "/v", "label": "View"}})
    assert col.render(SimpleNamespace(pk=None), SimpleNamespace()) == ""


def test_actions_column_render_buttons_menu_and_divider(monkeypatch):
    captured = []

    def fake_render_component(template_name, context):
        captured.append((template_name, context))
        if template_name == "common/ui/dropdown_menu_entry.html":
            return f"[item:{context['label']}]"
        return f"[menu:{context['children']}]"

    monkeypatch.setattr(
        columns.ActionsColumn, "render_component", staticmethod(fake_render_component)
    )

    col = columns.ActionsColumn(
        actions={
            "btn_only": {
                "url": lambda r: f"/edit/{r.pk}",
                "color": "primary",
                "label": "Edit",
                "in_menu": False,
            },
            "menu_only": {
                "url": lambda r: f"/info/{r.pk}",
                "title": "Info",
                "as_button": False,
            },
            "no_text": {
                "url": lambda r: f"/raw/{r.pk}",
                "as_button": False,
                "in_menu": True,
            },
            "danger": {
                "url": lambda r: f"/del/{r.pk}",
                "title": "Delete",
                "destructive": True,
            },
        }
    )
    table = SimpleNamespace(context={}, user=None)
    html = col.render(SimpleNamespace(pk=5), table)

    assert '<a href="/edit/5" class="btn btn-sm btn-primary">Edit</a>' in html
    assert "[menu:[item:Info]<hr>[item:Delete]]" in html
    assert len(captured) == 3


def test_actions_column_render_without_menu_items(monkeypatch):
    monkeypatch.setattr(
        columns.ActionsColumn,
        "render_component",
        staticmethod(lambda *args: pytest.fail("menu should not render")),
    )
    col = columns.ActionsColumn(
        actions={
            "hidden": {
                "url": "/x",
                "color": "primary",
                "label": "Hidden",
                "condition": lambda r: False,
            }
        }
    )
    html = col.render(SimpleNamespace(pk=1), SimpleNamespace(context={}))
    assert html == '<div class="action-column"></div>'
