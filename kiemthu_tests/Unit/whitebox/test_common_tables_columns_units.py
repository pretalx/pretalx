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


def test_colour_column_value_with_and_without_color_attr():
    class _Colored:
        color = "#ff0000"

        def __str__(self):
            return "Red"

    col = columns.ColourColumn()

    assert col.value(_Colored()) == "Red"
    assert col.value("plain") == "plain"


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


def test_actions_column_render_only_menu_or_only_danger(monkeypatch):
    monkeypatch.setattr(
        columns.ActionsColumn,
        "render_component",
        staticmethod(
            lambda tpl, ctx: f"({ctx['label']})"
            if tpl.endswith("entry.html")
            else f"[{ctx['children']}]"
        ),
    )

    col_menu_only = columns.ActionsColumn(
        actions={"m": {"url": lambda r: "/m", "title": "Menu", "as_button": False}}
    )
    assert "[(Menu)]" in col_menu_only.render(
        SimpleNamespace(pk=1), SimpleNamespace(context={})
    )

    col_danger_only = columns.ActionsColumn(
        actions={"d": {"url": lambda r: "/d", "label": "Drop", "destructive": True}}
    )
    assert "[(Drop)]" in col_danger_only.render(
        SimpleNamespace(pk=1), SimpleNamespace(context={})
    )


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
