# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-030` (`ActionsColumn.render`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/columns.py` (dòng 376–418)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_030_ActionsColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-030-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 4 → 11 → 12 → 13 → EXIT ; START → 1 → 3 → 4 → 5 → 7 → 8 → 9 → 4 → 11 → 12 → 13 → EXIT ; START → 1 → 3 → 4 → 5 → 7 → 9 → 10 → 4 → 11 → 12 → 13 → EXIT` | L377→L380 (Sai); L386→L387 (lặp); L386→L399 (thoát vòng lặp); L389→L390 (Đúng); L389→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L386 (Sai); L396→L397 (Đúng); L400→L401 (Đúng) |
| P2 | V2-030-WB-02 | `START → 1 → 3 → 4 → 11 → 13 → EXIT` | L377→L380 (Sai); L386→L399 (thoát vòng lặp); L400→L417 (Sai) |
| P3 | V2-030-WB-03 | `START → 1 → 2 → EXIT` | L377→L378 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-030-WB-01 | P1 | `test_actions_column_render_buttons_menu_and_divider` | captured = []; col = columns.ActionsColumn(actions={'btn_only': {'url': lambda r: f'/edit/{r.pk}', 'colo…; table = SimpleNamespace(context={}, user=None) (+1 thiết lập) | assert '<a href="/edit/5" class="btn btn-sm btn-primary">Edit</a>' in html; assert '[menu:[item:Info]<hr>[item:Delete]]' in html; assert len(captured) == 3 | L377→L380 (Sai); L386→L387 (lặp); L386→L399 (thoát vòng lặp); L389→L390 (Đúng); L389→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L386 (Sai); L396→L397 (Đúng); L400→L401 (Đúng) | Pass |
| V2-030-WB-02 | P2 | `test_actions_column_render_without_menu_items` | col = columns.ActionsColumn(actions={'hidden': {'url': '/x', 'color': 'primary', 'label':…; html = col.render(SimpleNamespace(pk=1), SimpleNamespace(context={})) | assert html == '<div class="action-column"></div>' | L377→L380 (Sai); L386→L399 (thoát vòng lặp); L400→L417 (Sai) | Pass |
| V2-030-WB-03 | P3 | `test_actions_column_render_empty_and_no_pk` | empty_col = columns.ActionsColumn(actions={}); col = columns.ActionsColumn(actions={'view': {'url': '/v', 'label': 'View'}}) | assert empty_col.render(SimpleNamespace(pk=1), SimpleNamespace()) == ''; assert col.render(SimpleNamespace(pk=None), SimpleNamespace()) == '' | L377→L378 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_030_ActionsColumn_render.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_030_ActionsColumn_render.py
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
```
