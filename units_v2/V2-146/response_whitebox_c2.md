# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-146` (`CssWidget.get_context`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 197–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_146_CssWidget_get_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-146-WB-01 | `START → 1 → 4 → EXIT` | L201→L206 (Sai) |
| P2 | V2-146-WB-02 | `START → 1 → 2 → 4 → EXIT` | L201→L202 (Đúng); L202→L206 (thoát vòng lặp) |
| P3 | V2-146-WB-03 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L201→L202 (Đúng); L202→L205 (lặp); L202→L206 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-146-WB-01 | P1 | `test_c2_no_widget_id` | _patch_super(monkeypatch, {'aria-invalid': 'true'}, [{'attrs': {}}]); widget = CssWidget(); ctx = widget.get_context('css', None, None) | assert ctx['widget']['has_error'] is True; assert 'id' not in ctx['widget']['subwidgets'][0]['attrs'] | L201→L206 (Sai) | Pass |
| V2-146-WB-02 | P2 | `test_c2_widget_id_with_zero_subwidgets` | _patch_super(monkeypatch, {'id': 'id_css'}, []); widget = CssWidget(); widget.widgets_names = [] (+1 thiết lập) | assert ctx['widget']['has_error'] is False; assert ctx['widget']['subwidgets'] == [] | L201→L202 (Đúng); L202→L206 (thoát vòng lặp) | Pass |
| V2-146-WB-03 | P3 | `test_c2_widget_id_with_two_subwidgets` | _patch_super(monkeypatch, {'id': 'id_css'}, [{'attrs': {}}, {'attrs': {}}]); widget = CssWidget(); ctx = widget.get_context('css', None, None) | assert ctx['widget']['has_error'] is False; assert [s['attrs']['id'] for s in ctx['widget']['subwidgets']] == ['id_css', 'id_css_text'] | L201→L202 (Đúng); L202→L205 (lặp); L202→L206 (thoát vòng lặp) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_146_CssWidget_get_context.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_146_CssWidget_get_context.py
# V2-146 (CssWidget.get_context) — Bộ test Hộp trắng (C2)
from django import forms
import pytest
from pretalx.common.forms.widgets import CssWidget

pytestmark = pytest.mark.unit


def _patch_super(monkeypatch, attrs, subwidgets):
    monkeypatch.setattr(
        forms.MultiWidget,
        "get_context",
        lambda self, name, value, in_attrs: {
            "widget": {"attrs": dict(attrs), "subwidgets": subwidgets}
        },
    )


def test_c2_no_widget_id(monkeypatch):
    # L201->L206 (Sai)
    _patch_super(monkeypatch, {"aria-invalid": "true"}, [{"attrs": {}}])
    widget = CssWidget()
    ctx = widget.get_context("css", None, None)
    assert ctx["widget"]["has_error"] is True
    assert "id" not in ctx["widget"]["subwidgets"][0]["attrs"]


def test_c2_widget_id_with_zero_subwidgets(monkeypatch):
    # L201->L202 (Đúng), L202->L206 (thoát vòng lặp 0 lần)
    _patch_super(monkeypatch, {"id": "id_css"}, [])
    widget = CssWidget()
    widget.widgets_names = []
    ctx = widget.get_context("css", None, None)
    assert ctx["widget"]["has_error"] is False
    assert ctx["widget"]["subwidgets"] == []


def test_c2_widget_id_with_two_subwidgets(monkeypatch):
    # L201->L202 (Đúng), L202->L205 (lặp 2 lần), L202->L206 (thoát vòng lặp)
    _patch_super(monkeypatch, {"id": "id_css"}, [{"attrs": {}}, {"attrs": {}}])
    widget = CssWidget()
    ctx = widget.get_context("css", None, None)
    assert ctx["widget"]["has_error"] is False
    assert [s["attrs"]["id"] for s in ctx["widget"]["subwidgets"]] == [
        "id_css",
        "id_css_text",
    ]
```
