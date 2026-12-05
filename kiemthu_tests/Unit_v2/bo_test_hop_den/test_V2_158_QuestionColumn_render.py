"""V2-158 (QuestionColumn.render) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): table.get_answer_for_question(record, self.question.id), table.context
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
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
