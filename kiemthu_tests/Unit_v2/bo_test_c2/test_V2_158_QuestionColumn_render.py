from types import SimpleNamespace
from unittest.mock import MagicMock

from django.template import Context

from pretalx.common.tables.columns import QuestionColumn, TemplateColumn


def _make_column():
    col = object.__new__(QuestionColumn)
    col.question = SimpleNamespace(id=11)
    col.placeholder = "EMPTY"
    return col


def test_c2_l517_true_no_answer(monkeypatch):
    """Nhánh L517->L518 (Đúng): answer falsy trả về self.placeholder."""
    super_render = MagicMock(return_value="rendered")
    monkeypatch.setattr(TemplateColumn, "render", super_render)

    col = _make_column()
    table = SimpleNamespace(get_answer_for_question=MagicMock(return_value=None))
    rec = SimpleNamespace(pk=1)

    assert col.render(rec, table, "v", "bc") == "EMPTY"
    table.get_answer_for_question.assert_called_once_with(rec, 11)
    super_render.assert_not_called()


def test_c2_l522_true_no_context_attr(monkeypatch):
    """Nhánh L517->L522 (Sai) và L522->L523 (Đúng via not hasattr): tạo Context()."""
    super_render = MagicMock(return_value="rendered_new")
    monkeypatch.setattr(TemplateColumn, "render", super_render)

    col = _make_column()
    table = SimpleNamespace(get_answer_for_question=lambda rec, qid: "ans")
    rec = SimpleNamespace(pk=2)

    assert col.render(rec, table, "v", "bc", extra=1) == "rendered_new"
    assert isinstance(table.context, Context)
    assert table.context["answer"] == "ans"
    super_render.assert_called_once_with(rec, table, "v", "bc", extra=1)


def test_c2_l522_true_context_is_none(monkeypatch):
    """Nhánh L522->L523 (Đúng via table.context is None): tạo Context()."""
    super_render = MagicMock(return_value="rendered_none_ctx")
    monkeypatch.setattr(TemplateColumn, "render", super_render)

    col = _make_column()
    table = SimpleNamespace(
        context=None,
        get_answer_for_question=lambda rec, qid: "ans2",
    )

    assert col.render(SimpleNamespace(), table, "v", "bc") == "rendered_none_ctx"
    assert isinstance(table.context, Context)
    assert table.context["answer"] == "ans2"


def test_c2_l522_false_existing_context(monkeypatch):
    """Nhánh L517->L522 (Sai) và L522->L524 (Sai): tái sử dụng table.context hiện có."""
    super_render = MagicMock(return_value="rendered_existing")
    monkeypatch.setattr(TemplateColumn, "render", super_render)

    col = _make_column()
    ctx = Context({"keep": True})
    table = SimpleNamespace(
        context=ctx,
        get_answer_for_question=lambda rec, qid: "ans3",
    )

    assert col.render(SimpleNamespace(), table, "v", "bc") == "rendered_existing"
    assert table.context is ctx
    assert table.context["keep"] is True
    assert table.context["answer"] == "ans3"
