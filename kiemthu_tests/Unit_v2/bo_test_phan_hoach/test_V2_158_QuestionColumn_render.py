"""V2-158 (QuestionColumn.render) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `table.get_answer_for_question(record, self.question.id)`, `table.context` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace

from django.template import Context

from pretalx.common.tables.columns import QuestionColumn, TemplateColumn


def _make_column(placeholder="-"):
    col = object.__new__(QuestionColumn)
    col.question = SimpleNamespace(id=7)
    col.placeholder = placeholder
    return col


def test_v2_158_bb_01_no_answer_returns_placeholder(monkeypatch):
    called = []
    monkeypatch.setattr(
        TemplateColumn,
        "render",
        lambda self, *a, **kw: called.append(True) or "rendered",
    )
    col = _make_column(placeholder="-")
    table = SimpleNamespace(get_answer_for_question=lambda rec, qid: None)

    assert col.render(SimpleNamespace(), table, None, None) == "-"
    assert called == []


def test_v2_158_bb_02_missing_context_creates_context(monkeypatch):
    monkeypatch.setattr(
        TemplateColumn,
        "render",
        lambda self, record, table, value, bound_column, **kw: f"out:{table.context['answer']}",
    )
    col = _make_column()
    table = SimpleNamespace(get_answer_for_question=lambda rec, qid: "Yes")

    result = col.render(SimpleNamespace(), table, None, None)

    assert result == "out:Yes"
    assert isinstance(table.context, Context)
    assert table.context["answer"] == "Yes"


def test_v2_158_bb_03_none_context_creates_context(monkeypatch):
    monkeypatch.setattr(
        TemplateColumn,
        "render",
        lambda self, record, table, value, bound_column, **kw: f"out:{table.context['answer']}",
    )
    col = _make_column()
    table = SimpleNamespace(
        context=None,
        get_answer_for_question=lambda rec, qid: "Yes",
    )

    result = col.render(SimpleNamespace(), table, None, None)

    assert result == "out:Yes"
    assert isinstance(table.context, Context)
    assert table.context["answer"] == "Yes"


def test_v2_158_bb_04_existing_context_is_reused(monkeypatch):
    monkeypatch.setattr(
        TemplateColumn,
        "render",
        lambda self, record, table, value, bound_column, **kw: f"out:{table.context['answer']}",
    )
    col = _make_column()
    existing_ctx = Context({"existing": 1})
    table = SimpleNamespace(
        context=existing_ctx,
        get_answer_for_question=lambda rec, qid: "Yes",
    )

    result = col.render(SimpleNamespace(), table, None, None)

    assert result == "out:Yes"
    assert table.context is existing_ctx
    assert table.context["existing"] == 1
    assert table.context["answer"] == "Yes"
