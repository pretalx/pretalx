# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-158` (`QuestionColumn.render`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/columns.py` (dòng 514–525)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_158_QuestionColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-158-WB-01 | `START → 1 → 2 → EXIT` | L517→L518 (Đúng) |
| P2 | V2-158-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L517→L522 (Sai); L522→L523 (Đúng) |
| P3 | V2-158-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L517→L522 (Sai); L522→L523 (Đúng) |
| P4 | V2-158-WB-04 | `START → 1 → 3 → 5 → EXIT` | L517→L522 (Sai); L522→L524 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-158-WB-01 | P1 | `test_c2_l517_true_no_answer` | super_render = MagicMock(return_value='rendered'); col = _make_column(); table = SimpleNamespace(get_answer_for_question=MagicMock(return_value=None)) (+1 thiết lập) | assert col.render(rec, table, 'v', 'bc') == 'EMPTY'; table.get_answer_for_question.assert_called_once_with(rec, 11); super_render.assert_not_called() | L517→L518 (Đúng) | Pass |
| V2-158-WB-02 | P2 | `test_c2_l522_true_no_context_attr` | super_render = MagicMock(return_value='rendered_new'); col = _make_column(); table = SimpleNamespace(get_answer_for_question=lambda rec, qid: 'ans') (+1 thiết lập) | assert col.render(rec, table, 'v', 'bc', extra=1) == 'rendered_new'; assert isinstance(table.context, Context); assert table.context['answer'] == 'ans' (+1 assert) | L517→L522 (Sai); L522→L523 (Đúng) | Pass |
| V2-158-WB-03 | P3 | `test_c2_l522_true_context_is_none` | super_render = MagicMock(return_value='rendered_none_ctx'); col = _make_column(); table = SimpleNamespace(context=None, get_answer_for_question=lambda rec, qid: 'ans2') | assert col.render(SimpleNamespace(), table, 'v', 'bc') == 'rendered_none_ctx'; assert isinstance(table.context, Context); assert table.context['answer'] == 'ans2' | L517→L522 (Sai); L522→L523 (Đúng) | Pass |
| V2-158-WB-04 | P4 | `test_c2_l522_false_existing_context` | super_render = MagicMock(return_value='rendered_existing'); col = _make_column(); ctx = Context({'keep': True}) (+1 thiết lập) | assert col.render(SimpleNamespace(), table, 'v', 'bc') == 'rendered_existing'; assert table.context is ctx; assert table.context['keep'] is True (+1 assert) | L517→L522 (Sai); L522→L524 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_158_QuestionColumn_render.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_158_QuestionColumn_render.py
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
```
